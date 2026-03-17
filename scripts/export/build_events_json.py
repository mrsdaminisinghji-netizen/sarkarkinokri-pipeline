
import json
from pathlib import Path

# ----------------------------
# CONFIG / PATHS
# ----------------------------
BASE_PATH = Path("/content/drive/MyDrive/sarkarkinokri-pipeline")
NORMALIZED_EVENTS_PATH = BASE_PATH / "normalized_data/lifecycle"
EVENTS_OUTPUT_PATH = BASE_PATH / "site_data/data/events"

# ----------------------------
# EXPORT ENGINE
# ----------------------------
def build_events_json():
    EVENTS_OUTPUT_PATH.mkdir(parents=True, exist_ok=True)
    
    all_events = []
    for event_file in NORMALIZED_EVENTS_PATH.glob("**/*.json"):
        try:
            with open(event_file, "r") as f:
                data = json.load(f)
                if isinstance(data, list):
                    all_events.extend(data)
                else:
                    all_events.append(data) # Assuming a single event per file or dict structure
        except Exception as e:
            print(f"Failed to load event file {event_file}: {e}")

    # For simplicity, saving all events into a single JSON file for now
    # In a real scenario, you might save them individually or in batches
    output_file = EVENTS_OUTPUT_PATH / "all_events.json"
    with open(output_file, "w") as f:
        json.dump(all_events, f, indent=2)
    print(f"Exported {len(all_events)} events to {output_file}")

# ----------------------------
# TEST / RUN
# ----------------------------
if __name__ == "__main__":
    build_events_json()
