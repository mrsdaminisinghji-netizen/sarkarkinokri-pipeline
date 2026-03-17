
import time
import logging
from pathlib import Path
import json

# ----------------------------
# CONFIG / PATHS
# ----------------------------
BASE_PATH = Path("/content/drive/MyDrive/sarkarkinokri-pipeline")
METRICS_LOG_PATH = BASE_PATH / "logs/performance_metrics.log"

# Ensure logs directory exists
METRICS_LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
logging.basicConfig(
    filename=METRICS_LOG_PATH,
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

class PerformanceTracker:
    def __init__(self, stage_name):
        self.stage_name = stage_name
        self.start_time = None
        self.end_time = None

    def start(self):
        self.start_time = time.time()
        logging.info(f"Stage '{self.stage_name}' started at {time.ctime(self.start_time)}")

    def stop(self, processed_items=0, success=True, details=None):
        self.end_time = time.time()
        duration = self.end_time - self.start_time if self.start_time else 0
        status = "SUCCESS" if success else "FAILURE"
        log_entry = {
            "stage": self.stage_name,
            "status": status,
            "duration_seconds": round(duration, 4),
            "processed_items": processed_items,
            "timestamp": time.ctime(self.end_time),
            "details": details or {}
        }
        logging.info(f"Stage '{self.stage_name}' finished. Status: {status}, Duration: {round(duration, 2)}s")
        # Optionally, save to a separate JSON metrics file for aggregation
        # with open(METRICS_LOG_PATH.parent / "aggregated_metrics.json", "a") as f:
        #     json.dump(log_entry, f)
        #     f.write("
")

if __name__ == '__main__':
    tracker = PerformanceTracker("Example Stage")
    tracker.start()
    time.sleep(2.5)
    tracker.stop(processed_items=100, details={"task": "data processing"})
    print("Performance metrics logged. Check logs/performance_metrics.log")
