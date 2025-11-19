import re

PATTERNS = {
    "email": re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"),
    "phone": re.compile(r"\+?\d[\d\s\-()]{7,}\d"),  # handles +1 (123) 456-7890 etc.
    "date": re.compile(r"\b(?:\d{1,2}[/-]\d{1,2}[/-]\d{2,4}|\w+ \d{1,2}, \d{4})\b"),
    "mrn": re.compile(r"\bMRN[: ]?\d{6,12}\b"),
    "address": re.compile(r"\d{1,5} [A-Za-z0-9 .]+ (Street|St|Road|Rd|Avenue|Ave)\b"),
    "social": re.compile(r"(https?://)?(www\.)?(twitter|instagram|linkedin|facebook)\.com/\S+|@\w+"),
}