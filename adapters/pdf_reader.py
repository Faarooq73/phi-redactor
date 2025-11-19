import fitz  # PyMuPDF
from phi_core.detector import detect_phi
from phi_core.audit import audit_event

def scan_pdf(pdf_path: str):
    """
    Scans a PDF for PHI (full names, phone numbers, social media, etc.),
    applies secure redaction if possible, otherwise visually redacts.
    """
    doc = fitz.open(pdf_path)
    all_detections = []

    # Check if secure redaction is supported
    secure_redaction_supported = (
        hasattr(fitz.Page, "add_redact_annot") and hasattr(doc, "apply_redactions")
    )

    for page_num, page in enumerate(doc):
        text = page.get_text()
        detections = detect_phi(text)
        all_detections.extend([{"page": page_num, **d} for d in detections])

        for d in detections:
            phi_text = text[d["span"][0]:d["span"][1]]
            rects = page.search_for(phi_text)

            for rect in rects:
                if secure_redaction_supported:
                    # Secure redaction: removes underlying text
                    page.add_redact_annot(
                        rect,
                        text=f"[REDACTED_{d['type'].upper()}]",
                        fill=(1, 1, 1),
                        text_color=(0, 0, 0)
                    )
                else:
                    # Visual redaction: white box + redacted label
                    page.draw_rect(rect, color=(1,1,1), fill=(1,1,1))
                    page.insert_textbox(
                        rect,
                        f"[REDACTED_{d['type'].upper()}]",
                        color=(0,0,0),
                        fontsize=12,
                        fontname="helv",
                        align=0
                    )

    # Apply secure redactions if supported
    if secure_redaction_supported:
        doc.apply_redactions()

    # Save redacted PDF
    out_path = pdf_path.replace(".pdf", "_REDACTED.pdf")
    doc.save(out_path)
    doc.close()

    # Audit log
    audit_event("scan_pdf", pdf_path, len(all_detections))

    return {
        "original": pdf_path,
        "redacted_pdf": out_path,
        "detections": all_detections,
        "secure_redaction": secure_redaction_supported
    }
