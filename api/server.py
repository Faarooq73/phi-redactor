from fastapi import FastAPI
from pydantic import BaseModel
from phi_core.detector import detect_phi
from phi_core.redactor import redact
from phi_core.access_control import require_role
from phi_core.audit import audit_event

app = FastAPI(title="Local PHI Scanner", version="1.0")

class ScanRequest(BaseModel):
    text: str

@app.post("/scan")
def scan_text(req: ScanRequest):
    require_role("standard")

    detections = detect_phi(req.text)
    redacted = redact(req.text, detections)

    audit_event("api_scan", "raw_text_input", len(detections))
    return {"detections": len(detections), "redacted": redacted}
