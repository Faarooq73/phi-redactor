from phi_core.detector import detect_phi
from phi_core.redactor import redact

text = """
Patient John Doe, MRN: 123456, lives at 123 Main Street.
Call him at +1-555-123-4567 or email john.doe@example.com
"""

detections = detect_phi(text)
print("Detections:", detections)

redacted = redact(text, detections)
print("\nRedacted Text:\n", redacted)
