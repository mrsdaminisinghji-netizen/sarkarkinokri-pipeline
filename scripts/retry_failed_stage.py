
import json
import logging
from pathlib import Path

# ----------------------------
# CONFIG / PATHS
# ----------------------------
BASE_PATH = Path("/content/drive/MyDrive/sarkarkinokri-pipeline")
FAILED_JOBS_QUEUE = BASE_PATH / "queue/failed_jobs_queue.json"
CRAWL_QUEUE = BASE_PATH / "queue/crawl_queue.json"
PARSE_QUEUE = BASE_PATH / "queue/parse_queue.json"
LOG_PATH = BASE_PATH / "logs/retry_failed_stage.log"

# Ensure logs directory exists
LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
logging.basicConfig(
    filename=LOG_PATH,
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

def load_queue(queue_file: Path) -> list:
    if queue_file.exists():
        try:
            with open(queue_file, "r") as f:
                return json.load(f)
        except Exception as e:
            logging.error(f"Failed to load queue file {queue_file}: {e}")
    return []

def save_queue(queue_file: Path, data: list):
    queue_file.parent.mkdir(parents=True, exist_ok=True)
    try:
        with open(queue_file, "w") as f:
            json.dump(data, f, indent=2)
    except Exception as e:
        logging.error(f"Failed to save queue file {queue_file}: {e}")

def retry_failed_jobs():
    logging.info("Starting retry process for failed jobs...")
    failed_jobs = load_queue(FAILED_JOBS_QUEUE)
    
    if not failed_jobs:
        logging.info("No failed jobs to retry.")
        return

    crawl_queue = load_queue(CRAWL_QUEUE)
    parse_queue = load_queue(PARSE_QUEUE)

    retried_count = 0
    new_failed_jobs = []

    for job in failed_jobs:
        stage = job.get("stage")
        original_job_data = job.get("original_job_data")
        
        if not stage or not original_job_data:
            logging.warning(f"Invalid failed job entry: {job}")
            continue

        # Simple retry logic: re-add to original queue
        if stage == "crawl":
            crawl_queue.append(original_job_data)
            logging.info(f"Retrying crawl job: {original_job_data.get('url')}")
            retried_count += 1
        elif stage == "parse":
            parse_queue.append(original_job_data)
            logging.info(f"Retrying parse job: {original_job_data.get('file_path')}")
            retried_count += 1
        else:
            # If stage is unknown, keep it in a new failed list for manual inspection
            new_failed_jobs.append(job)
            logging.warning(f"Unknown stage '{stage}' for failed job, keeping for review.")

    save_queue(CRAWL_QUEUE, crawl_queue)
    save_queue(PARSE_QUEUE, parse_queue)
    save_queue(FAILED_JOBS_QUEUE, new_failed_jobs) # Save remaining failed jobs

    logging.info(f"Completed retry process. {retried_count} jobs retried.")
    print(f"Retried {retried_count} failed jobs.")

if __name__ == '__main__':
    # Ensure the failed_jobs_queue.json exists for testing
    FAILED_JOBS_QUEUE.parent.mkdir(parents=True, exist_ok=True)
    if not FAILED_JOBS_QUEUE.exists():
        save_queue(FAILED_JOBS_QUEUE, [])
    
    # Example: add a dummy failed job for testing
    # failed_example = {
    #     "stage": "crawl",
    #     "error": "Connection Error",
    #     "timestamp": datetime.now().isoformat(),
    #     "original_job_data": {"source_id": "test_source", "type": "portal", "url": "http://bad.url", "priority": 5}
    # }
    # failed_jobs = load_queue(FAILED_JOBS_QUEUE)
    # failed_jobs.append(failed_example)
    # save_queue(FAILED_JOBS_QUEUE, failed_jobs)

    retry_failed_jobs()
