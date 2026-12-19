import csv
import re
from pathlib import Path

# Paths (Adjust to match your structure)
RESOURCE_DIR = Path(__file__).parent / "resources"
HEADER_CSV = RESOURCE_DIR / "iana_http_headers.csv"
OUTPUT_PY = Path(__file__).parent/ 'src' / 'http_server' / "core" / "headers.py"

def sanitize_identifier(name: str) -> str:
    """Converts a raw IANA header name into a valid, clean Python identifier."""
    sanitized = re.sub(r'[^a-zA-Z0-9_]', '_', name.strip())
    if sanitized and sanitized.isdigit():
        sanitized = f"_{sanitized}"
    return sanitized

def build_enum_file():
    enum_rows = []
    seen_identifiers = set()
    
    with open(HEADER_CSV, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            raw_name = row.get("Field Name", "")
            if not raw_name:
                continue
                
            raw_name_clean = raw_name.strip()
            clean_name = sanitize_identifier(raw_name_clean)
            
            if clean_name in seen_identifiers:
                continue
            seen_identifiers.add(clean_name)
            
            status = row.get("Status", "").strip().lower()
            template = row.get("Template", "").strip()
            reference = row.get("Reference", "").strip()
            
            escaped_raw = raw_name_clean.replace('"', '\\"')
            escaped_template = template.replace('"', '\\"')
            escaped_reference = reference.replace('"', '\\"')
            
            # Format row to match our new StrEnum __new__ constructor signature:
            # Identifier = (raw_name, status, template, reference)
            enum_rows.append(
                f'    {clean_name} = ("{escaped_raw}", "{status}", "{escaped_template}", "{escaped_reference}")'
            )

    py_content = f"""# Auto-generated StrEnum file. Do not edit manually.
from enum import StrEnum
from typing import Literal, Optional
from dataclasses import dataclass
class HttpHeader(StrEnum):
    \"\"\"IANA HTTP Headers compiled directly as a StrEnum for direct dictionary usage.\"\"\"
    status:str
    template:str
    raw_name:str
    reference:str    
    # Define enum members
{"\n".join(enum_rows)}

    def __new__(cls, raw_name: str, status: str, template: str, reference: str):
        # Assign the actual string value of the enum member to the raw IANA name
        obj = str.__new__(cls, raw_name)
        obj._value_ = raw_name
        
        # Attach the structural metadata properties
        obj.status = status
        obj.template = template
        obj.reference = reference
        return obj

    @classmethod
    def from_name(cls, name: str) -> Optional["HttpHeader"]:
        \"\"\"Finds a member case-insensitively by its raw HTTP string name.\"\"\"
        try:
            return cls(name.strip())
        except ValueError:
            # Fallback iteration for relaxed case-insensitive match if needed
            normalized = name.strip().lower()
            for member in cls:
                if member.lower() == normalized:
                    return member
            return None


@dataclass
class HeaderInstance:
    header: HttpHeader
    value: str

    @property
    def pair(self) -> dict[str, str]:
        return {{self.header.raw_name: self.value}}
"""
    
    OUTPUT_PY.write_text(py_content, encoding="utf-8")
    print(f"Successfully generated pure Python StrEnum file at {OUTPUT_PY}")

if __name__ == "__main__":
    build_enum_file()