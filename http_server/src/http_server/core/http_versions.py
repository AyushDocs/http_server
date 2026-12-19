from enum import Enum, StrEnum

class HTTPVersion(StrEnum):
    HTTP9="" #doesn;t actually get sent in basic protocol nothing is there here
    
    HTTP10="HTTP/1.0"
    HTTP11="HTTP/1.1"
    HTTP12="HTTP/2"
    HTTP13="HTTP/3"
    