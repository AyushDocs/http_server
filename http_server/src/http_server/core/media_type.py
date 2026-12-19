"""
Here we set up all the http media types straight from iana i.e https://www.iana.org/assignments/media-types
"""

import csv
from enum import Enum
from pathlib import Path

class AbstractMediaType(Enum):
	def __getattr__(self, name:str):
		if name.startswith('_'):
			raise AttributeError(f"'{self.__class__.__name__}' object has no attribute '{name}'")
		return self.value[name]



MEDIA_TYPE_CSV = Path(__file__).parent.parent.parent.parent / "resources" / "iana_media_types.csv"
print()

enum_data = {}
isEnumCreated=False
def configure():
	global isEnumCreated
	if isEnumCreated:
		global MediaType
		return MediaType
	with open(MEDIA_TYPE_CSV, mode="r", newline="", encoding="utf-8") as file:
		reader = csv.DictReader(file)
		for row in reader:
			name = row.pop("Name").strip()
			properties = {}
			for col_name, col_value in row.items():
				col_value = col_value.strip()
				properties[col_name] = col_value
				enum_data[name] = properties
	isEnumCreated=True
	return Enum(value='MediaType', names=enum_data, type=AbstractMediaType)


MediaType=configure()
print([name for name, member in MediaType.__members__.items()])