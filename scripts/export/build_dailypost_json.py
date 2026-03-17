
import json
from pathlib import Path
from datetime import datetime

# ----------------------------
# CONFIG / PATHS
# ----------------------------
BASE_PATH = Path("/content/drive/MyDrive/sarkarkinokri-pipeline")
NORMALIZED_UPDATES_PATH = BASE_PATH / "normalized_data/updates" # Or wherever normalized updates are stored
DAILIPOST_OUTPUT_PATH = BASE_PATH / "site_data/data/dailyposts"

# ----------------------------
# EXPORT ENGINE
# ----------------------------
def build_dailypost_json():
    DAILIPOST_OUTPUT_PATH.mkdir(parents=True, exist_ok=True)
    
    all_dailyposts = []
    for update_file in NORMALIZED_UPDATES_PATH.glob("**/*.json"):
        try:
            with open(update_file, "r") as f:
                data = json.load(f)
                if isinstance(data, list):
                    all_dailyposts.extend(data)
                else:
                    all_dailyposts.append(data) # Assuming a single update per file or dict structure
        except Exception as e:
            print(f"Failed to load update file {update_file}: {e}")

    # For simplicity, saving all dailyposts into a single JSON file for now
    output_file = DAILIPOST_OUTPUT_PATH / "all_dailyposts.json"
    with open(output_file, "w") as f:
        json.dump(all_dailyposts, f, indent=2)
    print(f"Exported {len(all_dailyposts)} dailyposts to {output_file}")

# ----------------------------
# TEST / RUN
# ----------------------------
if __name__ == "__main__":
    build_dailypost_json()
