import fitz  # PyMuPDF
import re
import os
import csv
from datetime import datetime

# -----------------------------
# PHI PATTERNS
# -----------------------------
PHI_PATTERNS = {
    "email": re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"),
    
    "phone_number": re.compile(
        r"(\+?\d{1,3}[-.\s]?)?(\(?\d{3}\)?[-.\s]?)\d{3}[-.\s]?\d{4}"
    ),

    "ssn": re.compile(r"\b\d{3}-\d{2}-\d{4}\b"),

    "dob": re.compile(
        r"\b(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})\b|"
        r"\b(\d{4}[/-]\d{1,2}[/-]\d{1,2})\b"
    )
}


# -----------------------------
# AUDIT LOG
# -----------------------------
def write_audit_log(filename, results, log="audit_log.csv"):
    exists = os.path.isfile(log)

    with open(log, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not exists:
            writer.writerow(["timestamp", "filename", "phi_type", "count"])

        ts = datetime.now().isoformat()
        for k, v in results.items():
            if v > 0:
                writer.writerow([ts, filename, k, v])


# -----------------------------
# MAIN REDACTION FUNCTION
# -----------------------------
def redact_pdf_black_boxes(pdf_path):
    doc = fitz.open(pdf_path)

    results = {key: 0 for key in PHI_PATTERNS}

    for page in doc:
        page_text = page.get_text()

        for label, pattern in PHI_PATTERNS.items():
            matches = pattern.findall(page_text)

            # flatten tuple regex groups
            if matches and isinstance(matches[0], tuple):
                matches = ["".join(m) for m in matches]

            results[label] += len(matches)

            for match in matches:
                if not match:
                    continue

                # find location(s)
                areas = page.search_for(match)

                for area in areas:
                    # draw black rectangle over PHI
                    page.add_redact_annot(area, fill=(0, 0, 0))

    # apply redactions (burn them in)
    doc.apply_redactions()

    # save
    out_path = pdf_path.replace(".pdf", "_REDACTED.pdf")
    doc.save(out_path)

    doc.close()

    # log counts
    write_audit_log(pdf_path, results)

    return results, out_path


# -----------------------------
# ENTRY POINT
# -----------------------------
if __name__ == "__main__":
    path = input("Enter PDF path to scan + redact: ")

    if not path.lower().endswith(".pdf"):
        print("❌ Only PDF redaction is supported in this mode.")
        exit()

    results, out = redact_pdf_black_boxes(path)

    print("\nPHI Found:", results)
    print("Redacted PDF created:", out)
    print("✔ Audit log updated.")
