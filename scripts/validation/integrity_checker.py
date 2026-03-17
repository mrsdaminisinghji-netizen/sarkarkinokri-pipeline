
import json
from pathlib import Path
import logging

# ----------------------------
# CONFIG / PATHS
# ----------------------------
BASE_PATH = Path("/content/drive/MyDrive/sarkarkinokri-pipeline")
NORMALIZED_DATA_PATH = BASE_PATH / "queue/normalized_queue.json"
LOG_PATH = BASE_PATH / "logs/integrity_checker.log"

LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
logging.basicConfig(
    filename=LOG_PATH,
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

def check_integrity(events: list) -> list:
    """Checks for critical missing fields in events."""
    valid_events = []
    for event in events:
        master_id = event.get("master_id", "N/A")
        # Basic checks for essential fields
        if not event.get("title"):
            logging.warning(f"Event {master_id}: Missing title. Skipping.")
            continue
        if not event.get("link"):
            logging.warning(f"Event {master_id}: Missing link. Skipping.")
            continue
        if not event.get("date"):
            logging.warning(f"Event {master_id}: Missing date. Skipping.")
            continue
        
        # Add more integrity checks as needed
        valid_events.append(event)
    return valid_events

if __name__ == '__main__':
    # Example usage
    dummy_events = [
        {"master_id": "id1", "title": "Job 1", "link": "http://link1.com", "date": "2024-01-01"},
        {"master_id": "id2", "title": "Job 2", "date": "2024-01-02"}, # Missing link
        {"master_id": "id3", "link": "http://link3.com", "date": "2024-01-03"}, # Missing title
    ]
    with open(NORMALIZED_DATA_PATH, "w") as f:
        json.dump(dummy_events, f, indent=2)
    
    print("--- Original Events ---")
    print(json.dumps(dummy_events, indent=2))

    checked_events = check_integrity(dummy_events)
    print("
--- Valid Events ---")
    print(json.dumps(checked_events, indent=2))

    # Clean up dummy file
    NORMALIZED_DATA_PATH.unlink(missing_ok=True)
