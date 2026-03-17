
import logging
from pathlib import Path

# ----------------------------
# CONFIG / PATHS
# ----------------------------
BASE_PATH = Path("/content/drive/MyDrive/sarkarkinokri-pipeline")
ERROR_LOG_PATH = BASE_PATH / "logs/error_tracker.log"

# Ensure logs directory exists
ERROR_LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
logging.basicConfig(
    filename=ERROR_LOG_PATH,
    level=logging.ERROR,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

def track_error(stage: str, error_message: str, details: dict = None):
    """Logs pipeline errors to a dedicated error tracking file."""
    log_entry = {
        "stage": stage,
        "error_message": error_message,
        "timestamp": datetime.now().isoformat()
    }
    if details:
        log_entry["details"] = details
    logging.error(json.dumps(log_entry))

if __name__ == '__main__':
    from datetime import datetime
    import json

    # Example usage
    track_error("Crawler", "Failed to fetch URL", {"url": "http://example.com", "status_code": 404})
    print("Error tracking example logged. Check logs/error_tracker.log")
