import sys
from phi_core.detector import detect_phi
from phi_core.redactor import redact
from phi_core.audit import audit_event

def monitor_logs(stream_name="stdin"):
    for line in sys.stdin:
        detections = detect_phi(line)

        if detections:
            redacted = redact(line, detections)
            audit_event("log_redaction", stream_name, len(detections))
            print(redacted, end="")
        else:
            print(line, end="")
