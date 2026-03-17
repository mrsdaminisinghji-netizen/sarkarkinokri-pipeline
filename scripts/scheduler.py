
import time
import schedule
import subprocess
import logging
from datetime import datetime
from pathlib import Path

# ----------------------------
# CONFIG / PATHS
# ----------------------------
BASE_PATH = Path("/content/drive/MyDrive/sarkarkinokri-pipeline")
LOG_PATH = BASE_PATH / "logs/scheduler.log"

# Ensure logs directory exists
LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
logging.basicConfig(
    filename=LOG_PATH,
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

# ----------------------------
# SCHEDULER ENGINE
# ----------------------------
def run_pipeline_job():
    logging.info("Attempting to run the main pipeline script.")
    try:
        # Assuming run_pipeline.py is in the scripts directory
        result = subprocess.run(
            ["python3", str(BASE_PATH / "scripts/run_pipeline.py")],
            capture_output=True,
            text=True,
            check=True
        )
        logging.info("Pipeline script executed successfully.")
        logging.info("Stdout:" + result.stdout)
        if result.stderr:
            logging.warning("Stderr:" + result.stderr)
    except subprocess.CalledProcessError as e:
        logging.error(f"Pipeline script failed with error: {e}")
        logging.error("Stdout:" + e.stdout)
        logging.error("Stderr:" + e.stderr)
    except Exception as e:
        logging.error(f"An unexpected error occurred while running the pipeline: {e}")


if __name__ == '__main__':
    logging.info("Scheduler started.")
    
    # Schedule the pipeline to run every day at a specific time (e.g., 03:00 AM UTC)
    schedule.every().day.at("03:00").do(run_pipeline_job)
    
    # Or for testing, schedule to run every few minutes
    # schedule.every(5).minutes.do(run_pipeline_job)

    while True:
        schedule.run_pending()
        time.sleep(1) # sleep for 1 second
