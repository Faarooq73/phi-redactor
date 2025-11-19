import os
import json
from adapters.pdf_reader import scan_pdf

def scan_pdf_folder(folder_path, output_log="audit_log.json"):
    """
    Scans all PDFs in a folder, redacts PHI, and writes an audit log.
    """
    if not os.path.isdir(folder_path):
        raise ValueError(f"Folder '{folder_path}' does not exist.")

    summary_log = []

    for filename in os.listdir(folder_path):
        if not filename.lower().endswith(".pdf"):
            continue

        pdf_path = os.path.join(folder_path, filename)
        try:
            result = scan_pdf(pdf_path)
            summary_log.append({
                "file": filename,
                "redacted_pdf": os.path.basename(result["redacted_pdf"]),
                "num_phi_detected": len(result["detections"]),
                "phi_types": list(set(d["type"] for d in result["detections"])),
                "secure_redaction": result["secure_redaction"]
            })
            print(f"✅ Processed '{filename}' - PHI detected: {len(result['detections'])}")
        except Exception as e:
            print(f"❌ Error scanning '{filename}': {e}")

    # Save audit log
    with open(output_log, "w", encoding="utf-8") as f:
        json.dump(summary_log, f, indent=4)

    print(f"\nAudit log saved to '{output_log}'")
    return summary_log


if __name__ == "__main__":
    folder = input("Enter path to PDF folder: ").strip()
    scan_pdf_folder(folder)
