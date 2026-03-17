
import os
import json
import feedparser
from datetime import datetime

PIPELINE_ROOT = "/content/drive/MyDrive/sarkarkinokri-pipeline"

RAW_DIR = os.path.join(PIPELINE_ROOT, "raw_sources")
PARSE_QUEUE = os.path.join(PIPELINE_ROOT, "queue/parse_queue.json")

HEADERS = {
    "User-Agent": "Mozilla/5.0 SarkarKinokriBot"
}

def save_raw_rss(source_id, feed_data, parser_type='rss_parser'):
    source_dir = os.path.join(RAW_DIR, source_id)
    os.makedirs(source_dir, exist_ok=True)

    # Use a unique filename for the RSS feed, e.g., using timestamp
    filename = f"rss_feed_{int(datetime.utcnow().timestamp())}.json"
    filepath = os.path.join(source_dir, filename)

    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(feed_data, f, indent=2)

    return filepath

def add_to_parse_queue_rss(source_id, filepath, parser_type='rss_parser'):
    queue = []

    if os.path.exists(PARSE_QUEUE):
        with open(PARSE_QUEUE, "r") as f:
            queue = json.load(f)

    job = {
        "source_id": source_id,
        "file_path": filepath,
        "parser": parser_type, # Use the parser_type argument
        "created_at": datetime.utcnow().isoformat()
    }

    queue.append(job)

    with open(PARSE_QUEUE, "w") as f:
        json.dump(queue, f, indent=2)

def crawl_rss(job): 
    url = job.get("url")
    source_id = job.get("source_id")

    print(f"Crawling RSS {source_id} -> {url}")

    try:
        feed = feedparser.parse(url, agent=HEADERS["User-Agent"])

        if feed.bozo:
            print(f"RSS parse error for {url}: {feed.bozo_exception}")

        feed_data = {
            "feed": {
                "title": getattr(feed.feed, 'title', None),
                "link": getattr(feed.feed, 'link', None),
                "description": getattr(feed.feed, 'description', None),
                "updated": getattr(feed.feed, 'updated', None)
            },
            "entries": []
        }

        for entry in feed.entries:
            feed_data["entries"].append({
                "title": getattr(entry, 'title', None),
                "link": getattr(entry, 'link', None),
                "summary": getattr(entry, 'summary', None),
                "published": getattr(entry, 'published', None)
            })

        if not feed_data["entries"] and not feed.bozo:
            print(f"No entries found in RSS feed for {url}")
            return

        filepath = save_raw_rss(source_id, feed_data, parser_type='rss_parser')
        add_to_parse_queue_rss(source_id, filepath, parser_type='rss_parser')
        print("Saved:", filepath)

    except Exception as e:
        print("RSS Crawler error:", e)

