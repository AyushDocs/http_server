from typing import List

from http_server.core.headers import HeaderInstance
from http_server.core.http_versions import HTTPVersion
from http_server.core.status_codes import HttpStatus


class HttpResponse:
    response:HttpStatus 
    headers:List[HeaderInstance]
    body:str
    version:HTTPVersion
    

    def __str__(self):
        return f"{self.version} {self.response.code} {self.response.description}\r\n" \
        + "\r\n".join([f"{header.header.raw_name}:{header.value}" for header in self.headers])\
        + "\r\n"\
        +self.body