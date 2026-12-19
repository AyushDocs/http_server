from dataclasses import dataclass
from enum import Enum
from socket import socket
from typing import Iterator, Optional, Dict, List

from requests import head
from http_server.core.headers import HeaderInstance, HttpHeader
from http_server.core.http_versions import HTTPVersion
from http_server.core.methods import HttpMethod
from http_server.core.request_parser import HttpRequest

class HttpRequestParseState(Enum):
	COLLECTING_REQUEST_LINE="COLLECTING_REQUEST_LINE"
	COLLECTING_HEADERS="COLLECTING_HEADERS"
	COLLECTING_BODY="COLLECTING_BODY"
	END_BODY="END_BODY"

class HttpRequestBuilder:
	method: HttpMethod
	path: str
	query: Optional[Dict[str, str | List[str]]]
	version: HTTPVersion
	headers: Optional[Dict[str, HeaderInstance]]
	body: str
	state: HttpRequestParseState= HttpRequestParseState.COLLECTING_REQUEST_LINE
	buffer: bytearray=bytearray()
	running: bool=True
	client_socket: socket
	request_line = None
	header_block = None
	request_body = None
	body_expected = 0
 
	def __init__(self, client_socket: socket):
		self.client_socket = client_socket

	def _parse_headers(self, block: bytes) -> dict:
		headers = {}
		for raw_line in block.split(b"\r\n"):
			key, sep, value = raw_line.partition(b":")
			if not sep:
				raise ValueError(f"malformed header line: {raw_line!r}")
			headers[key.strip().lower().decode("iso-8859-1")] = value.strip().decode("iso-8859-1")
		return headers

	def _content_length(self) -> int:
		try:
				if not self.headers:
					return 0
				cl=self.headers.get("content-length")
				if not cl:
					return 	0
				content_length=cl.value
				return int(content_length)
		except ValueError:
			raise ValueError("invalid content-length header")

	def handle_state(self) -> bool:
		if self.state == HttpRequestParseState.COLLECTING_REQUEST_LINE:
			line, sep, rest = self.buffer.partition(b"\r\n")
			if not sep:
				return False
			self.request_line = line
			self.buffer[:] = rest
			self.state = HttpRequestParseState.COLLECTING_HEADERS
			return True

		if self.state == HttpRequestParseState.COLLECTING_HEADERS:
			index = self.buffer.find(b"\r\n\r\n")
			if index == -1:
				return False
			header_block = bytes(self.buffer[:index])
			del self.buffer[:index + 4]
			self.header_block = header_block
			self.headers = self._parse_headers(header_block)
			self.body_expected = self._content_length()
			self.state = HttpRequestParseState.COLLECTING_BODY if self.body_expected > 0 else HttpRequestParseState.END_BODY
			return True

		if self.state == HttpRequestParseState.COLLECTING_BODY:
			if len(self.buffer) < self.body_expected:
				return False
			self.request_body = bytes(self.buffer[:self.body_expected])
			del self.buffer[:self.body_expected]
			self.state = HttpRequestParseState.END_BODY
			return True

		return False

	def _reset(self):
		self.request_line = None
		self.header_block = None
		self.headers = None
		self.request_body = None
		self.body_expected = 0
		self.state = HttpRequestParseState.COLLECTING_REQUEST_LINE

	def build(self) -> HttpRequest:
		if self.request_line is None or self.header_block is None:
			raise ValueError("function called too early first populate with data")
		method, path, query, version = HttpRequest.parse_request_line(self.request_line.decode("iso-8859-1"))
		headers = HttpRequest.parse_headers(self.header_block.decode("iso-8859-1"))
		body = self.request_body.decode("iso-8859-1") if self.request_body else ""
		return HttpRequest(method=method, path=path, query=query, version=version, headers=headers, body=body)

	def parse(self) -> Iterator[HttpRequest]:
		while self.running:
			data = self.client_socket.recv(1024)
			if not data:
				break
			self.buffer.extend(data)
			while True:
				if not self.handle_state():
					break
				if self.state == HttpRequestParseState.END_BODY:
					yield self.build()
					self._reset()