
import json
import logging
from pathlib import Path
from datetime import datetime
from hashlib import sha256
from urllib.parse import urlparse, urljoin

# ----------------------------
# CONFIG / PATHS
# ----------------------------
BASE_PATH = Path("/content/drive/MyDrive/sarkarkinokri-pipeline")
PARSE_QUEUE_PATH = BASE_PATH / "queue/parse_queue.json"
NORMALIZED_OUTPUT_PATH = BASE_PATH / "queue/normalized_queue.json"
LOG_PATH = BASE_PATH / "logs/normalizer.log"

# Ensure logs directory exists
LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
logging.basicConfig(
    filename=LOG_PATH,
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

# ----------------------------
# UTILS
# ----------------------------
def normalize_date(date_str: str) -> str:
    """Try to parse multiple date formats and return YYYY-MM-DD"""
    if not date_str:
        return ""
    for fmt in ("%Y-%m-%d", "%d-%m-%Y", "%d/%m/%Y", "%d %b %Y", "%b %d, %Y"):
        try:
            dt = datetime.strptime(date_str.strip(), fmt)
            return dt.strftime("%Y-%m-%d")
        except:
            continue
    # If parsing fails, return original
    return date_str.strip()


def normalize_url(url: str, base_url=None) -> str:
    """Ensure URL is absolute and clean"""
    if not url:
        return ""
    url = url.strip()
    if base_url and not urlparse(url).netloc:
        url = urljoin(base_url, url)
    return url


def normalize_text(text: str) -> str:
    """Trim, remove extra spaces, normalize quotes"""
    return " ".join(text.replace("’", "'").replace("“", '"').replace("”", '"').split())


def generate_master_id(source_id: str, title: str, date: str) -> str:
    """Generate unique master_id for a job"""
    raw = f"{source_id}|{title}|{date}"
    return sha256(raw.encode("utf-8")).hexdigest()


# ----------------------------
# NORMALIZER ENGINE
# ----------------------------
def normalize_queue():
    try:
        with open(PARSE_QUEUE_PATH, "r") as f:
            jobs = json.load(f)
    except Exception as e:
        logging.error(f"Failed to load parse queue: {str(e)}")
        return

    normalized_jobs = []
    seen_master_ids = set()

    for job in jobs:
        title = normalize_text(job.get("title", ""))
        link = normalize_url(job.get("link", ""))
        date = normalize_date(job.get("date", ""))
        source_id = job.get("source_id", "")
        job_type = job.get("type", "unknown")

        master_id = generate_master_id(source_id, title, date)
        if master_id in seen_master_ids:
            continue  # Deduplicate
        seen_master_ids.add(master_id)

        normalized_job = {
            "master_id": master_id,
            "title": title,
            "link": link,
            "date": date,
            "source_id": source_id,
            "type": job_type
        }

        # Include first 5000 chars of raw_text if present (from PDFs)
        if "raw_text" in job:
            normalized_job["raw_text"] = job["raw_text"][:5000]

        normalized_jobs.append(normalized_job)

    # Save normalized output
    NORMALIZED_OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    try:
        with open(NORMALIZED_OUTPUT_PATH, "w") as f:
            json.dump(normalized_jobs, f, indent=2)
        logging.info(f"Normalized queue generated: {len(normalized_jobs)} jobs")
        print(f"Normalized queue generated: {len(normalized_jobs)} jobs")
    except Exception as e:
        logging.error(f"Failed to save normalized queue: {str(e)}")
        print(f"Failed to save normalized queue: {str(e)}")


# ----------------------------
# TEST / RUN
# ----------------------------
if __name__ == "__main__":
    normalize_queue()
