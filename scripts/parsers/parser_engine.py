
import json
import logging
from pathlib import Path
from datetime import datetime
import pdfplumber

# ----------------------------
# CONFIG / PATHS
# ----------------------------
BASE_PATH = Path("/content/drive/MyDrive/sarkarkinokri-pipeline")
RAW_PATH = BASE_PATH / "data/raw"
PARSE_QUEUE_PATH = BASE_PATH / "queue/parse_queue.json"
LOG_PATH = BASE_PATH / "logs/parser_engine.log"

# Ensure logs directory exists
LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
logging.basicConfig(
    filename=LOG_PATH,
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

# ----------------------------
# HELPER PARSERS
# ----------------------------
def parse_portal_json(file_path: Path, source_id: str):
    """Parse portal JSON files"""
    try:
        with open(file_path, "r") as f:
            data = json.load(f)

        parsed = []
        for item in data.get("jobs", []):
            parsed.append({
                "title": item.get("title", "").strip(),
                "link": item.get("link", "").strip(),
                "date": item.get("date", ""),
                "source_id": source_id,
                "type": "portal"
            })
        logging.info(f"Parsed portal file {file_path}: {len(parsed)} items")
        return parsed
    except Exception as e:
        logging.error(f"Failed to parse portal JSON {file_path}: {str(e)}")
        return []


def parse_rss_json(file_path: Path, source_id: str):
    """Parse RSS JSON feeds"""
    try:
        with open(file_path, "r") as f:
            data = json.load(f)

        parsed = []
        for item in data.get("items", []):
            parsed.append({
                "title": item.get("title", "").strip(),
                "link": item.get("link", "").strip(),
                "date": item.get("pubDate", ""),
                "source_id": source_id,
                "type": "rss"
            })
        logging.info(f"Parsed RSS file {file_path}: {len(parsed)} items")
        return parsed
    except Exception as e:
        logging.error(f"Failed to parse RSS JSON {file_path}: {str(e)}")
        return []


def parse_pdf(file_path: Path, source_id: str):
    """Parse PDF files using pdfplumber"""
    parsed = []
    try:
        with pdfplumber.open(file_path) as pdf:
            text_pages = []
            for page in pdf.pages:
                text = page.extract_text()
                if text:
                    text_pages.append(text)

            full_text = "
".join(text_pages).strip()

            # Store first 5000 characters for JSON queue to avoid huge JSON
            parsed.append({
                "title": file_path.stem,
                "link": str(file_path),
                "date": datetime.now().strftime("%Y-%m-%d"),
                "source_id": source_id,
                "type": "pdf",
                "raw_text": full_text[:5000]
            })

        logging.info(f"Parsed PDF {file_path}: {len(parsed)} items")
    except Exception as e:
        logging.error(f"Failed to parse PDF {file_path}: {str(e)}")

    return parsed

# ----------------------------
# PARSER ENGINE
# ----------------------------
def build_parse_queue():
    parse_jobs = []

    # Loop over all raw JSON files
    for file_path in RAW_PATH.glob("json/*.json"):
        source_id = file_path.stem.split("_")[0]
        if "portal" in file_path.parent.name.lower():
            parse_jobs.extend(parse_portal_json(file_path, source_id))
        elif "rss" in file_path.parent.name.lower():
            parse_jobs.extend(parse_rss_json(file_path, source_id))

    # Loop over all PDFs
    for file_path in RAW_PATH.glob("pdf/*.pdf"):
        source_id = file_path.stem.split("_")[0]
        parse_jobs.extend(parse_pdf(file_path, source_id))

    # Save parse queue
    PARSE_QUEUE_PATH.parent.mkdir(parents=True, exist_ok=True)
    try:
        with open(PARSE_QUEUE_PATH, "w") as f:
            json.dump(parse_jobs, f, indent=2)
        logging.info(f"Parse queue generated: {len(parse_jobs)} jobs")
        print(f"Parse queue generated: {len(parse_jobs)} jobs")
    except Exception as e:
        logging.error(f"Failed to save parse queue: {str(e)}")
        print(f"Failed to save parse queue: {str(e)}")


# ----------------------------
# TEST / RUN
# ----------------------------
if __name__ == "__main__":
    build_parse_queue()
