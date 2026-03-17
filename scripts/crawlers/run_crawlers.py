
import json
import os
from scripts.crawlers.portal_crawler import crawl_portal
from scripts.crawlers.rss_crawler import crawl_rss
from scripts.crawlers.pdf_crawler import crawl_pdf

PIPELINE_ROOT = "/content/drive/MyDrive/sarkarkinokri-pipeline"

QUEUE_FILE = os.path.join(PIPELINE_ROOT, "queue/crawl_queue.json")

def load_queue():
    if not os.path.exists(QUEUE_FILE):
        print("crawl_queue.json not found")
        return []

    with open(QUEUE_FILE,"r") as f:
        return json.load(f)

def run():

    queue = load_queue()

    print(f"Crawler jobs: {len(queue)}")

    for job in queue:

        source_type = job.get("type","portal")

        try:

            if source_type == "portal":
                crawl_portal(job)

            elif source_type == "rss":
                crawl_rss(job)

            elif source_type == "pdf":
                crawl_pdf(job)

            else:
                print("Unknown source type:",source_type)

        except Exception as e:
            print("Crawler error:",e)


if __name__ == "__main__":
    run()
