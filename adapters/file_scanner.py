import json
import csv
from phi_core.detector import detect_phi
from phi_core.redactor import redact
from phi_core.audit import audit_event

def scan_text_file(path: str):
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        text = f.read()

    detections = detect_phi(text)
    redacted = redact(text, detections)

    audit_event("scan_text_file", path, len(detections))
    return redacted


def scan_json_file(path: str):
    with open(path, "r") as f:
        data = json.load(f)

    text = json.dumps(data)
    detections = detect_phi(text)
    redacted = redact(text, detections)

    audit_event("scan_json_file", path, len(detections))
    return redacted


def scan_csv_file(path: str):
    rows = []
    with open(path, "r") as f:
        reader = csv.reader(f)
        for r in reader:
            rows.append(" ".join(r))

    text = "\n".join(rows)
    detections = detect_phi(text)
    redacted = redact(text, detections)

    audit_event("scan_csv_file", path, len(detections))
    return redacted
