# Auto-generated HTTP Status Code Enum file. Do not edit manually.
from enum import Enum

class HttpStatus(Enum):
    """IANA HTTP Status Codes compiled directly from CSV for full IDE typing support."""
    
    # Define enum members with positional property tuples
    Continue = (100, "Continue", "[RFC9110, Section 15.2.1]")
    Switching_Protocols = (101, "Switching Protocols", "[RFC9110, Section 15.2.2]")
    Processing = (102, "Processing", "[RFC2518]")
    Early_Hints = (103, "Early Hints", "[RFC8297]")
    Upload_Resumption_Supported = (104, "Upload Resumption Supported (TEMPORARY - registered 2024-11-13, extension registered 2025-09-15, expires 2026-11-13)", "[draft-ietf-httpbis-resumable-upload-05]")
    OK = (200, "OK", "[RFC9110, Section 15.3.1]")
    Created = (201, "Created", "[RFC9110, Section 15.3.2]")
    Accepted = (202, "Accepted", "[RFC9110, Section 15.3.3]")
    Non_Authoritative_Information = (203, "Non-Authoritative Information", "[RFC9110, Section 15.3.4]")
    No_Content = (204, "No Content", "[RFC9110, Section 15.3.5]")
    Reset_Content = (205, "Reset Content", "[RFC9110, Section 15.3.6]")
    Partial_Content = (206, "Partial Content", "[RFC9110, Section 15.3.7]")
    Multi_Status = (207, "Multi-Status", "[RFC4918]")
    Already_Reported = (208, "Already Reported", "[RFC5842]")
    IM_Used = (226, "IM Used", "[RFC3229]")
    Multiple_Choices = (300, "Multiple Choices", "[RFC9110, Section 15.4.1]")
    Moved_Permanently = (301, "Moved Permanently", "[RFC9110, Section 15.4.2]")
    Found = (302, "Found", "[RFC9110, Section 15.4.3]")
    See_Other = (303, "See Other", "[RFC9110, Section 15.4.4]")
    Not_Modified = (304, "Not Modified", "[RFC9110, Section 15.4.5]")
    Use_Proxy = (305, "Use Proxy", "[RFC9110, Section 15.4.6]")
    Unknown = (306, "(Unused)", "[RFC9110, Section 15.4.7]")
    Temporary_Redirect = (307, "Temporary Redirect", "[RFC9110, Section 15.4.8]")
    Permanent_Redirect = (308, "Permanent Redirect", "[RFC9110, Section 15.4.9]")
    Bad_Request = (400, "Bad Request", "[RFC9110, Section 15.5.1]")
    Unauthorized = (401, "Unauthorized", "[RFC9110, Section 15.5.2]")
    Payment_Required = (402, "Payment Required", "[RFC9110, Section 15.5.3]")
    Forbidden = (403, "Forbidden", "[RFC9110, Section 15.5.4]")
    Not_Found = (404, "Not Found", "[RFC9110, Section 15.5.5]")
    Method_Not_Allowed = (405, "Method Not Allowed", "[RFC9110, Section 15.5.6]")
    Not_Acceptable = (406, "Not Acceptable", "[RFC9110, Section 15.5.7]")
    Proxy_Authentication_Required = (407, "Proxy Authentication Required", "[RFC9110, Section 15.5.8]")
    Request_Timeout = (408, "Request Timeout", "[RFC9110, Section 15.5.9]")
    Conflict = (409, "Conflict", "[RFC9110, Section 15.5.10]")
    Gone = (410, "Gone", "[RFC9110, Section 15.5.11]")
    Length_Required = (411, "Length Required", "[RFC9110, Section 15.5.12]")
    Precondition_Failed = (412, "Precondition Failed", "[RFC9110, Section 15.5.13]")
    Content_Too_Large = (413, "Content Too Large", "[RFC9110, Section 15.5.14]")
    URI_Too_Long = (414, "URI Too Long", "[RFC9110, Section 15.5.15]")
    Unsupported_Media_Type = (415, "Unsupported Media Type", "[RFC9110, Section 15.5.16]")
    Range_Not_Satisfiable = (416, "Range Not Satisfiable", "[RFC9110, Section 15.5.17]")
    Expectation_Failed = (417, "Expectation Failed", "[RFC9110, Section 15.5.18]")
    Unknown_418 = (418, "(Unused)", "[RFC9110, Section 15.5.19]")
    Misdirected_Request = (421, "Misdirected Request", "[RFC9110, Section 15.5.20]")
    Unprocessable_Content = (422, "Unprocessable Content", "[RFC9110, Section 15.5.21]")
    Locked = (423, "Locked", "[RFC4918]")
    Failed_Dependency = (424, "Failed Dependency", "[RFC4918]")
    Too_Early = (425, "Too Early", "[RFC8470]")
    Upgrade_Required = (426, "Upgrade Required", "[RFC9110, Section 15.5.22]")
    Precondition_Required = (428, "Precondition Required", "[RFC6585]")
    Too_Many_Requests = (429, "Too Many Requests", "[RFC6585]")
    Request_Header_Fields_Too_Large = (431, "Request Header Fields Too Large", "[RFC6585]")
    Unavailable_For_Legal_Reasons = (451, "Unavailable For Legal Reasons", "[RFC7725]")
    Internal_Server_Error = (500, "Internal Server Error", "[RFC9110, Section 15.6.1]")
    Not_Implemented = (501, "Not Implemented", "[RFC9110, Section 15.6.2]")
    Bad_Gateway = (502, "Bad Gateway", "[RFC9110, Section 15.6.3]")
    Service_Unavailable = (503, "Service Unavailable", "[RFC9110, Section 15.6.4]")
    Gateway_Timeout = (504, "Gateway Timeout", "[RFC9110, Section 15.6.5]")
    HTTP_Version_Not_Supported = (505, "HTTP Version Not Supported", "[RFC9110, Section 15.6.6]")
    Variant_Also_Negotiates = (506, "Variant Also Negotiates", "[RFC2295]")
    Insufficient_Storage = (507, "Insufficient Storage", "[RFC4918]")
    Loop_Detected = (508, "Loop Detected", "[RFC5842]")
    Not_Extended = (510, "Not Extended (OBSOLETED)", "[RFC2774][Status change of HTTP experiments to Historic]")
    Network_Authentication_Required = (511, "Network Authentication Required", "[RFC6585]")

    def __init__(self, code: int, description: str, reference: str):
        """Assigns positional tuple arguments to explicit instance attributes."""
        self.code = code
        self.description = description
        self.reference = reference

    @classmethod
    def from_code(cls, code: int | str) -> "HttpStatus | None":
        """Finds a status enum member matching the given integer or numeric string code."""
        try:
            target_code = int(code)
        except (ValueError, TypeError):
            return None
            
        for member in cls:
            if member.code == target_code:
                return member
        return None
