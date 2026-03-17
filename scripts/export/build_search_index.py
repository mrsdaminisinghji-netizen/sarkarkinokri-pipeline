
import json
from pathlib import Path

# ----------------------------
# CONFIG / PATHS
# ----------------------------
BASE_PATH = Path("/content/drive/MyDrive/sarkarkinokri-pipeline")
EVENTS_PATH = BASE_PATH / "site_data/data/events"
SEARCH_INDEX_OUTPUT_PATH = BASE_PATH / "site_data/data/search_index.json"

# ----------------------------
# EXPORT ENGINE
# ----------------------------
def build_search_index():
    all_searchable_data = []
    for event_file in EVENTS_PATH.glob("**/*.json"):
        try:
            with open(event_file, "r") as f:
                data = json.load(f)
                # Assuming each event file contains a list of events or a single event
                if isinstance(data, list):
                    all_searchable_data.extend([{
                        "id": ev.get("master_id"),
                        "title": ev.get("title"),
                        "description": ev.get("short_description", ev.get("title")),
                        "link": ev.get("link"),
                        "category": ev.get("category"),
                        "tags": ev.get("tags", [])
                    } for ev in data])
                elif isinstance(data, dict):
                    all_searchable_data.append({
                        "id": data.get("master_id"),
                        "title": data.get("title"),
                        "description": data.get("short_description", data.get("title")),
                        "link": data.get("link"),
                        "category": data.get("category"),
                        "tags": data.get("tags", [])
                    })
        except Exception as e:
            print(f"Failed to load event file {event_file}: {e}")

    SEARCH_INDEX_OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(SEARCH_INDEX_OUTPUT_PATH, "w") as f:
        json.dump(all_searchable_data, f, indent=2)
    print(f"Exported {len(all_searchable_data)} items to search index at {SEARCH_INDEX_OUTPUT_PATH}")

# ----------------------------
# TEST / RUN
# ----------------------------
if __name__ == "__main__":
    build_search_index()
