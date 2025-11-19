import sys
import threading
import time
import requests

from adapters.pdf_reader import scan_pdf
from adapters.log_stream import monitor_logs

# -------------------------------
# Robust text file scanner
# -------------------------------
def scan_text_file_robust(file_path):
    """
    Reads a text file safely with multiple encodings
    and returns its content as a string.
    """
    encodings = ["utf-8", "cp1252", "latin1"]
    for enc in encodings:
        try:
            with open(file_path, "r", encoding=enc, errors="ignore") as f:
                return f.read()
        except Exception:
            continue
    raise ValueError(f"Cannot read file '{file_path}' with tried encodings: {encodings}")

# -------------------------------
# Helper to get user input
# -------------------------------
def get_file_path(prompt):
    path = input(prompt).strip()
    return path if path else None

# -------------------------------
# 1️⃣ Test Text File Scanner
# -------------------------------
text_file = get_file_path("Enter path to text file for scanning (or leave blank to skip): ")
if text_file:
    try:
        redacted_text = scan_text_file_robust(text_file)
        print("\n--- Redacted Text File ---\n")
        print(redacted_text)
    except FileNotFoundError:
        print(f"Text file '{text_file}' not found, skipping.")
    except Exception as e:
        print(f"Error reading text file: {e}")

# -------------------------------
# 2️⃣ Test PDF Scanner
# -------------------------------
pdf_file = get_file_path("Enter path to PDF file for scanning (or leave blank to skip): ")
if pdf_file:
    try:
        redacted_pdf = scan_pdf(pdf_file)
        print("\n--- Redacted PDF ---\n")
        print(redacted_pdf)
    except FileNotFoundError:
        print(f"PDF file '{pdf_file}' not found, skipping.")
    except Exception as e:
        print(f"Error scanning PDF: {e}")

# -------------------------------
# 3️⃣ Test FastAPI API
# -------------------------------
api_test_text = get_file_path("Enter text to test FastAPI API (or leave blank to skip): ")
if api_test_text:
    # Start FastAPI in a separate thread
    def run_api():
        import uvicorn
        uvicorn.run("api.server:app", host="127.0.0.1", port=8000, log_level="warning")

    api_thread = threading.Thread(target=run_api, daemon=True)
    api_thread.start()
    time.sleep(2)  # wait for server to start

    try:
        response = requests.post(
            "http://127.0.0.1:8000/scan",
            json={"text": api_test_text}
        )
        print("\n--- FastAPI Response ---\n")
        print(response.json())
    except Exception as e:
        print("API test failed:", e)

# -------------------------------
# 4️⃣ Test Log Stream Scanner
# -------------------------------
log_file = get_file_path("Enter path to log file for scanning (or leave blank to skip): ")
if log_file:
    try:
        print("\n--- Redacted Log Stream ---\n")
        monitor_logs(log_file)
    except FileNotFoundError:
        print(f"Log file '{log_file}' not found, skipping.")
