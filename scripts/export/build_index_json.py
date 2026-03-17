
import json
from pathlib import Path
from datetime import datetime

# ----------------------------
# CONFIG / PATHS
# ----------------------------
BASE_PATH = Path("/content/drive/MyDrive/sarkarkinokri-pipeline")
NORMALIZED_DATA_PATH = BASE_PATH / "queue/normalized_queue.json" # This should be where normalized events are stored
INDEX_JSON_OUTPUT_PATH = BASE_PATH / "site_data/data/index.json"

# ----------------------------
# EXPORT ENGINE
# ----------------------------
def build_index():
    try:
        with open(NORMALIZED_DATA_PATH, "r") as f:
            normalized_jobs = json.load(f)
    except Exception as e:
        print(f"Failed to load normalized queue: {str(e)}")
        return

    # For now, just create a simple index with all normalized jobs
    index_content = {
        "jobsdata": [], # Placeholder for actual job data (e.g., from validated_data/jobsdata)
        "events": normalized_jobs,
        "dailyposts": [] # Placeholder for daily post data
    }

    INDEX_JSON_OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    try:
        with open(INDEX_JSON_OUTPUT_PATH, "w") as f:
            json.dump(index_content, f, indent=2)
        print(f"Index JSON built successfully at {INDEX_JSON_OUTPUT_PATH}")
    except Exception as e:
        print(f"Failed to save index JSON: {str(e)}")


# ----------------------------
# TEST / RUN
# ----------------------------
if __name__ == "__main__":
    build_index()
