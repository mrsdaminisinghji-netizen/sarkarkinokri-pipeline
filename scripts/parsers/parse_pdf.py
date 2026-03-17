
import pdfplumber
import logging
from pathlib import Path
from datetime import datetime

# Configure logging for parse_pdf.py
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def parse(pdf_path: Path):
    """Extracts text content from a PDF file using pdfplumber."""
    text_content = ""
    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                text = page.extract_text()
                if text:
                    text_content += text + "
"
        logging.info(f"Successfully extracted text from {pdf_path.name}")
        return {"text_content": text_content.strip()}
    except Exception as e:
        logging.error(f"Error parsing PDF {pdf_path.name}: {e}")
        return {"error": str(e)}

if __name__ == '__main__':
    # Example usage (for testing purposes)
    # Create a dummy PDF file for testing
    dummy_pdf_path = Path("/content/drive/MyDrive/sarkarkinokri-pipeline/data/raw/pdf/dummy.pdf")
    dummy_pdf_path.parent.mkdir(parents=True, exist_ok=True)
    with open(dummy_pdf_path, "wb") as f:
        f.write(b"%PDF-1.4
1 0 obj<</Type/Catalog/Pages 2 0 R>>endobj 2 0 obj<</Type/Pages/Count 1/Kids[3 0 R]>>endobj 3 0 obj<</Type/Page/MediaBox[0 0 612 792]/Contents 4 0 R/Parent 2 0 R>>endobj 4 0 obj<</Length 100>>stream
BT /F1 12 Tf 100 700 Td (This is a dummy PDF file for testing.) Tj ET
endstream
endobj
xref
0 5
0000000000 65535 f
0000000010 00000 n
0000000053 00000 n
0000000122 00000 n
0000000216 00000 n
trailer<</Size 5/Root 1 0 R>>startxref
315
%%EOF")

    result = parse(dummy_pdf_path)
    if "text_content" in result:
        print("Extracted Text:", result["text_content"])
    else:
        print("Error:", result["error"])
