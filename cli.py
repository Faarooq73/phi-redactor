import argparse
from adapters.file_scanner import scan_text_file, scan_pdf, scan_csv_file, scan_json_file

def main():
    parser = argparse.ArgumentParser(description="PHI Detector CLI")
    parser.add_argument("path", help="File path to scan")
    args = parser.parse_args()

    path = args.path.lower()
    if path.endswith(".txt"):
        print(scan_text_file(args.path))
    elif path.endswith(".pdf"):
        print(scan_pdf(args.path))
    elif path.endswith(".csv"):
        print(scan_csv_file(args.path))
    elif path.endswith(".json"):
        print(scan_json_file(args.path))
    else:
        print("Unsupported file type.")

if __name__ == "__main__":
    main()
