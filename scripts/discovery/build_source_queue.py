
import json
import os
from datetime import datetime, timezone

PIPELINE_ROOT = "/content/drive/MyDrive/sarkarkinokri-pipeline"

SOURCE_REGISTRY = os.path.join(PIPELINE_ROOT, "sources/source_registry.json")
QUEUE_FILE = os.path.join(PIPELINE_ROOT, "queue/crawl_queue.json")

def load_sources():
    if not os.path.exists(SOURCE_REGISTRY):
        print("Source registry not found")
        return []

    with open(SOURCE_REGISTRY, "r") as f:
        data = json.load(f)

    return data.get("sources", [])

def build_queue():
    sources = load_sources()

    queue = []
    seen_urls = set()

    for src in sources:

        if src.get("active", True) is False:
            continue

        url = src.get("url")
        if not url:
            continue

        if url in seen_urls:
            continue

        seen_urls.add(url)

        job = {
            "source_id": src.get("source_id"),
            "type": src.get("type", "portal"),
            "url": url,
            "priority": src.get("priority", 5),
            "created_at": datetime.now(timezone.utc).isoformat()
        }

        queue.append(job)

    return queue


def save_queue(queue):

    os.makedirs(os.path.dirname(QUEUE_FILE), exist_ok=True)

    with open(QUEUE_FILE, "w") as f:
        json.dump(queue, f, indent=2)

    print(f"Crawl queue created: {len(queue)} jobs")


def main():

    print("Building crawl queue...")

    queue = build_queue()

    save_queue(queue)

    print("Discovery phase completed")


if __name__ == "__main__":
    main()
