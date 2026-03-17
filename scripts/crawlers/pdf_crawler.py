
import os
import json
import requests
from datetime import datetime
from requests.adapters import HTTPAdapter
from requests.packages.urllib3.util.retry import Retry

PIPELINE_ROOT = "/content/drive/MyDrive/sarkarkinokri-pipeline"

RAW_DIR = os.path.join(PIPELINE_ROOT, "raw_sources")
PARSE_QUEUE = os.path.join(PIPELINE_ROOT, "queue/parse_queue.json")

HEADERS = {
    "User-Agent": "Mozilla/5.0 SarkarKinokriBot"
}

def save_raw_pdf(source_id, content, parser_type='pdf_parser'):
    source_dir = os.path.join(RAW_DIR, source_id)
    os.makedirs(source_dir, exist_ok=True)

    filename = f"pdf_{int(datetime.utcnow().timestamp())}.pdf"
    filepath = os.path.join(source_dir, filename)

    with open(filepath, "wb") as f:
        f.write(content) # Write content as bytes for PDF

    return filepath


def add_to_parse_queue_pdf(source_id, filepath, parser_type='pdf_parser'):
    queue = []

    if os.path.exists(PARSE_QUEUE):
        with open(PARSE_QUEUE, "r") as f:
            queue = json.load(f)

    job = {
        "source_id": source_id,
        "file_path": filepath,
        "parser": parser_type, # Specify PDF parser
        "created_at": datetime.utcnow().isoformat()
    }

    queue.append(job)

    with open(PARSE_QUEUE, "w") as f:
        json.dump(queue, f, indent=2)


def crawl_pdf(job):
    url = job.get("url")
    source_id = job.get("source_id")

    print(f"Crawling PDF {source_id} -> {url}")

    # Configure retry strategy
    retries = Retry(total=3, backoff_factor=1, status_forcelist=[500, 502, 503, 504])
    adapter = HTTPAdapter(max_retries=retries)

    http = requests.Session()
    http.mount("http://", adapter)
    http.mount("https://", adapter)

    try:
        # Use the session for the request
        response = http.get(url, headers=HEADERS, timeout=60)

        if response.status_code != 200:
            print("Failed:", response.status_code)
            return

        if 'application/pdf' not in response.headers.get('Content-Type', ''):
            print(f"URL {url} did not return a PDF. Content-Type: {response.headers.get('Content-Type')}")
            return

        filepath = save_raw_pdf(source_id, response.content, parser_type='pdf_parser')

        add_to_parse_queue_pdf(source_id, filepath, parser_type='pdf_parser')

        print("Saved:", filepath)

    except requests.exceptions.ConnectTimeout as ct:
        print(f"PDF Crawler error: Connection timed out for {url}: {ct}")
    except requests.exceptions.RequestException as re:
        print(f"PDF Crawler error: Request failed for {url}: {re}")
    except Exception as e:
        print("PDF Crawler error:", e)

