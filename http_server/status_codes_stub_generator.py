import csv
import re
from pathlib import Path

# Paths matched to your requested workspace structure
RESOURCE_DIR = Path(__file__).parent / "resources"
HEADER_CSV = RESOURCE_DIR / "iana_http_status_codes.csv"
OUTPUT_PY = Path(__file__).parent / 'src' / 'http_server' / 'core' / "status_codes.py"

def sanitize_description_to_variable(description: str) -> str:
    """
    Converts a descriptive text (e.g. 'Moved Permanently') into a clean,
    valid Python variable identifier (e.g. 'Moved_Permanently').
    """
    # Remove any extra info inside parentheses like (TEMPORARY...) or (Unused)
    clean_desc = re.sub(r'\(.*?\)', '', description).strip()
    
    # Replace any non-alphanumeric character sequences with a single underscore
    sanitized = re.sub(r'[^a-zA-Z0-9_]', '_', clean_desc)
    
    # Strip trailing/leading underscores and compress duplicates
    sanitized = re.sub(r'_+', '_', sanitized).strip('_')
    
    # Fallback to a placeholder identifier if description became empty
    if not sanitized:
        sanitized = "Unknown"
        
    return sanitized

def build_status_enum_file():
    enum_rows = []
    seen_codes = set()
    seen_identifiers = set()
    
    # Ensure the target directory branch exists before writing
    OUTPUT_PY.parent.mkdir(parents=True, exist_ok=True)
    
    with open(HEADER_CSV, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            raw_value = row.get("Value", "").strip()
            description = row.get("Description", "").strip()
            reference = row.get("Reference", "").strip()
            
            if not raw_value or not description:
                continue
                
            # Skip unassigned or reserved blocks containing a hyphen (e.g., '105-199')
            if '-' in raw_value or "unassigned" in description.lower():
                continue
            
            # Guard against structural value duplicates
            if raw_value in seen_codes:
                continue
            seen_codes.add(raw_value)
            
            # Generate the variable key name from the description text
            variable_key = sanitize_description_to_variable(description)
            
            # Enum member names must be unique; disambiguate collisions with the code value
            if variable_key in seen_identifiers:
                variable_key = f"{variable_key}_{raw_value}"
            seen_identifiers.add(variable_key)
            
            # Escape internal double quotes for valid generation layout syntax
            escaped_desc = description.replace('"', '\\"')
            escaped_ref = reference.replace('"', '\\"')
            
            # Format row: Key_Name = (int_code_value, description, reference)
            enum_rows.append(
                f'    {variable_key} = ({int(raw_value)}, "{escaped_desc}", "{escaped_ref}")'
            )

    # Build the target code module file template
    py_content = f"""# Auto-generated HTTP Status Code Enum file. Do not edit manually.
from enum import Enum

class HttpStatus(Enum):
    \"\"\"IANA HTTP Status Codes compiled directly from CSV for full IDE typing support.\"\"\"
    
    # Define enum members with positional property tuples
{"\n".join(enum_rows)}

    def __init__(self, code: int, description: str, reference: str):
        \"\"\"Assigns positional tuple arguments to explicit instance attributes.\"\"\"
        self.code = code
        self.description = description
        self.reference = reference

    @classmethod
    def from_code(cls, code: int | str) -> "HttpStatus | None":
        \"\"\"Finds a status enum member matching the given integer or numeric string code.\"\"\"
        try:
            target_code = int(code)
        except (ValueError, TypeError):
            return None
            
        for member in cls:
            if member.code == target_code:
                return member
        return None
"""
    
    OUTPUT_PY.write_text(py_content, encoding="utf-8")
    print(f"Successfully generated pure Python Enum file at {OUTPUT_PY}")

if __name__ == "__main__":
    build_status_enum_file()
