from dataclasses import dataclass
from enum import Enum
from typing import Optional


class SameSite(str, Enum):
    STRICT = "Strict"
    LAX = "Lax"
    NONE = "None"


@dataclass
class Cookie:
    name: str
    value: str

    @staticmethod
    def parse(cookie_str: str) -> "Cookie":
        if not cookie_str:
            raise ValueError("Cookie string cannot be empty")

        name, separator, value = cookie_str.partition("=")

        name = name.strip()
        value = value.strip()

        if not separator or not name:
            raise ValueError(f"Invalid cookie: {cookie_str}")

        return Cookie(
            name=name,
            value=value,
        )

    @staticmethod
    def parse_multiple(cookie_str: str) -> list["Cookie"]:
        if not cookie_str:
            raise ValueError("Cookie string cannot be empty")

        cookies = list(map(Cookie.parse, filter(None, map(str.strip, cookie_str.split(";")))))

        if not cookies:
            raise ValueError("No cookies found")

        return cookies

    def __str__(self) -> str:
        return f"{self.name}={self.value}"


@dataclass
class SetCookie:
    """
    Represents a Set-Cookie response header.

    Example:
        Set-Cookie: session=abc123; Path=/; HttpOnly; Secure
    """

    name: str
    value: str
    domain: Optional[str] = None
    path: Optional[str] = None
    secure: bool = False
    httponly: bool = False
    max_age: Optional[int] = None
    expires: Optional[str] = None
    same_site: Optional[SameSite] = None

    def is_session_cookie(self) -> bool:
        return self.max_age is None and self.expires is None

    @staticmethod
    def parse(cookie_str: str) -> "SetCookie":
        if not cookie_str:
            raise ValueError("Set-Cookie string cannot be empty")

        parts = [part.strip() for part in cookie_str.split(";")]

        name, separator, value = parts[0].partition("=")

        name = name.strip()
        value = value.strip()

        if not separator or not name:
            raise ValueError(f"Invalid cookie: {parts[0]}")

        cookie = SetCookie(
            name=name,
            value=value,
        )

        for part in parts[1:]:
            if not part:
                continue

            key, separator, value = part.partition("=")

            key = key.strip().lower()
            value = value.strip()

            if key == "secure":
                if separator:
                    raise ValueError("Secure must not have a value")
                cookie.secure = True

            elif key == "httponly":
                if separator:
                    raise ValueError("HttpOnly must not have a value")
                cookie.httponly = True

            elif key == "domain":
                if not separator or not value:
                    raise ValueError("Domain requires a value")
                cookie.domain = value

            elif key == "path":
                if not separator or not value:
                    raise ValueError("Path requires a value")
                cookie.path = value

            elif key == "max-age":
                if not separator or not value:
                    raise ValueError("Max-Age requires a value")
                try:
                    cookie.max_age = int(value)
                except ValueError:
                    raise ValueError(f"Invalid Max-Age value: {value}")

            elif key == "expires":
                if not separator or not value:
                    raise ValueError("Expires requires a value")
                cookie.expires = value

            elif key == "samesite":
                if not separator or not value:
                    raise ValueError("SameSite requires a value")
                try:
                    cookie.same_site = SameSite(value)
                except ValueError:
                    raise ValueError(f"Invalid SameSite value: {value}")

            else:
                raise ValueError(f"Unknown cookie attribute: {key}")

        return cookie

    @staticmethod
    def parse_multiple(cookie_strings: list[str]) -> list["SetCookie"]:
        """
        Parse multiple Set-Cookie header values.

        IMPORTANT:
        Each list element must represent one Set-Cookie header.

        Do not comma-split Set-Cookie headers because Expires
        can itself contain a comma.

        Example:

            Set-Cookie: session=abc; Path=/; HttpOnly
            Set-Cookie: theme=dark; Max-Age=3600
        """

        if not cookie_strings:
            raise ValueError("Cookie strings cannot be empty")

        return [
            SetCookie.parse(cookie_str)
            for cookie_str in cookie_strings
            if cookie_str
        ]

    def delete_cookie_str(self) -> str:
        return f"{self.name}=; Max-Age=0;"

    def __str__(self) -> str:
        parts = [f"{self.name}={self.value}"]

        if self.domain is not None:
            parts.append(f"Domain={self.domain}")

        if self.path is not None:
            parts.append(f"Path={self.path}")

        if self.secure:
            parts.append("Secure")

        if self.httponly:
            parts.append("HttpOnly")

        if self.max_age is not None:
            parts.append(f"Max-Age={self.max_age}")

        if self.expires is not None:
            parts.append(f"Expires={self.expires}")

        if self.same_site is not None:
            parts.append(f"SameSite={self.same_site.value}")

        return "; ".join(parts)