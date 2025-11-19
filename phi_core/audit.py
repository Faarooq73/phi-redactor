import json
import datetime
import getpass
import os

AUDIT_FILE = "audit_log.jsonl"

def audit_event(event_type: str, file_scanned: str, detections_count: int):
    entry = {
        "timestamp": datetime.datetime.utcnow().isoformat() + "Z",
        "user": getpass.getuser(),
        "event": event_type,
        "file": file_scanned,
        "detections": detections_count
    }

    # append as JSONL
    with open(AUDIT_FILE, "a") as f:
        f.write(json.dumps(entry) + "\n")
