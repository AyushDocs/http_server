from typing import Dict, List, Optional
from enum import StrEnum
from .query_parser import parse_query

class Protocol(StrEnum):
    HTTP = "http"
    HTTPS = "https"


class URL:
    protocol: str
    host: str
    port: Optional[int]
    path: str
    query: Optional[Dict[str, str | List[str]]]
    fragment: Optional[str]

    def __init__(self, url: str):
        if not url:
            raise ValueError("url is empty")

        scheme, sep, rest = url.partition("://")
        if not sep:
            raise ValueError(":// missing in url")

        self.protocol = scheme
        if self.protocol not in Protocol:
            raise ValueError(f"protocol is {self.protocol} not in {list(Protocol.__members__)}")

        rest, sep, fragment = rest.partition("#")
        self.fragment = fragment or None

        rest, sep, query = rest.partition("?")
        self.query = parse_query(query) if sep else None

        path_part, sep, path_tail = rest.partition("/")
        if sep:
            self.path = "/" + path_tail
            authority = path_part
        else:
            self.path = "/"
            authority = rest

        _, sep, host_port = authority.partition("@")
        if sep:
            authority = host_port

        host, sep, port_str = authority.rpartition(":")
        if not sep:
            self.host = authority
            self.port = None
        else:
            if not port_str.isdigit():
                raise ValueError(f"port is invalid {port_str}")
            port = int(port_str)
            if port < 0 or port > 65535:
                raise ValueError(f"port is invalid {port_str}")
            self.port = port
            self.host = host