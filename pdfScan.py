import sys
from adapters.pdf_reader import scan_pdf

def main():
    if len(sys.argv) < 2:
        print("Usage: python quick_test_pdf.py <path_to_pdf>")
        sys.exit(1)

    pdf_path = sys.argv[1]

    try:
        redacted = scan_pdf(pdf_path)
        print("\n--- Redacted PDF Text ---\n")
        print(redacted)
    except FileNotFoundError:
        print(f"Error: PDF file '{pdf_path}' not found.")
    except Exception as e:
        print(f"Error scanning PDF: {e}")

if __name__ == "__main__":
    main()
