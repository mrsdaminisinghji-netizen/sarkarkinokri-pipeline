
import json
from pathlib import Path

# ----------------------------
# CONFIG / PATHS
# ----------------------------
BASE_PATH = Path("/content/drive/MyDrive/sarkarkinokri-pipeline")
NORMALIZED_DATA_PATH = BASE_PATH / "queue/normalized_queue.json"
PROCESSED_EVENTS_STATE_FILE = BASE_PATH / "state/processed_events.json"

# ----------------------------
# DEDUPLICATION LOGIC
# ----------------------------
def dedupe_events(events: list) -> list:
    """Removes duplicate events based on master_id and filters out already processed events."""
    unique_events = []
    seen_master_ids = set()
    already_processed_master_ids = load_processed_events_state()

    for event in events:
        master_id = event.get("master_id")
        if master_id and master_id not in seen_master_ids and master_id not in already_processed_master_ids:
            unique_events.append(event)
            seen_master_ids.add(master_id)
    
    return unique_events

def load_processed_events_state() -> set:
    """Loads master_ids of events that have already been processed."""
    if PROCESSED_EVENTS_STATE_FILE.exists():
        with open(PROCESSED_EVENTS_STATE_FILE, "r") as f:
            return set(json.load(f))
    return set()

def save_processed_events_state(master_ids: set):
    """Saves master_ids of processed events to prevent future re-processing."""
    PROCESSED_EVENTS_STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(PROCESSED_EVENTS_STATE_FILE, "w") as f:
        json.dump(list(master_ids), f, indent=2)

# ----------------------------
# TEST / RUN
# ----------------------------
if __name__ == "__main__":
    # Create a dummy normalized_queue.json for testing
    dummy_normalized_queue = [
        {"master_id": "id1", "title": "Job 1"},
        {"master_id": "id2", "title": "Job 2"},
        {"master_id": "id1", "title": "Job 1 Duplicate"}, # Duplicate
        {"master_id": "id3", "title": "Job 3"}
    ]
    with open(NORMALIZED_DATA_PATH, "w") as f:
        json.dump(dummy_normalized_queue, f, indent=2)

    # Simulate some already processed events
    save_processed_events_state({"id2"})

    print("
--- Original Normalized Queue ---")
    print(json.dumps(dummy_normalized_queue, indent=2))

    deduped = dedupe_events(dummy_normalized_queue)
    print("
--- Deduped Events ---")
    print(json.dumps(deduped, indent=2))

    # Clean up dummy files
    NORMALIZED_DATA_PATH.unlink(missing_ok=True)
    PROCESSED_EVENTS_STATE_FILE.unlink(missing_ok=True)
