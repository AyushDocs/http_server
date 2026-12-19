from dataclasses import dataclass
from typing import Optional, Dict, List
from http_server.core import query_parser
from http_server.core.headers import HeaderInstance, HttpHeader
from http_server.core.http_versions import HTTPVersion
from http_server.core.methods import HttpMethod

@dataclass
class HttpRequest:
    method: HttpMethod
    path: str
    query: Optional[Dict[str, str | List[str]]]
    version: HTTPVersion
    headers: Dict[str, HeaderInstance]
    body: str
    
    @staticmethod
    def parse_headers(header_str: str) -> Dict[str, HeaderInstance]:
        if not header_str:
            raise ValueError("headers should not be empty")
        headers = header_str.split("\r\n")
        mp = {}
        for header in headers:
            if not header.strip():
                continue
            key, sep, value = header.partition(':')
            if not sep or not value:
                raise ValueError(f"Malformed header line: {header}")
                
            key = key.strip()
            value = value.strip()
            
            header_enum = HttpHeader.from_name(key)
            if header_enum is None:
                raise ValueError(f"Unknown HTTP header is being used: {key}")
            
            # Use the canonical lowercased/standardized string as the unique dictionary lookup key
            lookup_key = header_enum.value.lower()
            if lookup_key in mp:
                raise ValueError(f"Duplicate header input found: {key}")
            
            mp[lookup_key] = HeaderInstance(header=header_enum, value=value)
        return mp
        
    @staticmethod
    def parse_request_line(request_line: str):
        parts = request_line.split(" ")
        if len(parts) != 3:
            raise ValueError("Request line does not contain 3 parts")
        method, url, version = parts
        
        if not method or method not in HttpMethod.__members__.values():
            raise ValueError(f"Method not found or invalid: {method}")
        if version not in HTTPVersion.__members__.values():
            raise ValueError(f"HTTP version not found or unsupported: {version}")
            
        i = url.find('?')
        if i != -1:
            query = query_parser.parse_query(url[i+1:])
            path = url[:i]
        else:
            path = url
            query = {}
        return HttpMethod(method), path, query, HTTPVersion(version)

    @staticmethod
    def validate_body_size(request: "HttpRequest"):
        content_length_key = HttpHeader.Content_Length.value.lower()
        
        if content_length_key not in request.headers and request.body:
            raise ValueError("Body is set but Content-Length header is missing")
            
        if content_length_key in request.headers:
            content_length_header = request.headers[content_length_key]
            try:
                expected_bytes = int(content_length_header.value)
            except ValueError:
                raise ValueError(f"Invalid Content-Length header value: {content_length_header.value}")
            
            # FIX: HTTP content length counts total Octets (Bytes), not bits. Removed *8 multiplier.
            actual_bytes = len(request.body.encode('utf-8'))
            if expected_bytes != actual_bytes:
                raise ValueError(f"Length mismatch: Header states {expected_bytes} bytes, but body is {actual_bytes} bytes")
        
    @staticmethod
    def parse(request_str: str) -> "HttpRequest":
        if not request_str:
            raise ValueError("Request string is empty")
        request_line, _, rest = request_str.partition("\r\n")
        if not rest or not _:
            raise ValueError("Headers not defined in request payload")
            
        method, path, query, version = HttpRequest.parse_request_line(request_line)
        headers_part, _, body = rest.partition('\r\n\r\n')
        
        parsed_headers = HttpRequest.parse_headers(headers_part)
        request = HttpRequest(headers=parsed_headers, body=body, version=version, method=method, path=path, query=query)
        HttpRequest.validate_body_size(request)
        return request
