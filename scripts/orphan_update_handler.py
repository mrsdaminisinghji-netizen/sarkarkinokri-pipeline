
import json
from pathlib import Path
import logging
from datetime import datetime

# ----------------------------
# CONFIG / PATHS
# ----------------------------
BASE_PATH = Path("/content/drive/MyDrive/sarkarkinokri-pipeline")
NORMALIZED_UPDATES_PATH = BASE_PATH / "normalized_data/updates"
NORMALIZED_LIFECYCLE_PATH = BASE_PATH / "normalized_data/lifecycle"
ORPHAN_UPDATES_LOG = BASE_PATH / "logs/orphan_updates.log"

# Ensure logs directory exists
ORPHAN_UPDATES_LOG.parent.mkdir(parents=True, exist_ok=True)
logging.basicConfig(
    filename=ORPHAN_UPDATES_LOG,
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

def find_orphan_updates():
    logging.info("Starting orphan update handler...")
    
    # Load all normalized updates
    all_updates = []
    for update_file in NORMALIZED_UPDATES_PATH.glob("**/*.json"):
        try:
            with open(update_file, "r") as f:
                data = json.load(f)
                if isinstance(data, list):
                    all_updates.extend(data)
                else:
                    all_updates.append(data)
        except Exception as e:
            logging.error(f"Failed to load update file {update_file}: {e}")

    # Load all normalized lifecycle events (to get valid master_ids)
    valid_master_ids = set()
    for event_file in NORMALIZED_LIFECYCLE_PATH.glob("**/*.json"):
        try:
            with open(event_file, "r") as f:
                data = json.load(f)
                if isinstance(data, list):
                    for ev in data:
                        valid_master_ids.add(ev.get("master_id"))
                elif isinstance(data, dict):
                    valid_master_ids.add(data.get("master_id"))
        except Exception as e:
            logging.error(f"Failed to load lifecycle event file {event_file}: {e}")

    orphan_updates = []
    for update in all_updates:
        if update.get("master_id") not in valid_master_ids:
            orphan_updates.append(update)
            logging.warning(f"Orphan Update Found: {update.get('master_id')} - {update.get('title')}")
    
    if orphan_updates:
        logging.info(f"Found {len(orphan_updates)} orphan updates.")
        # Optionally, save orphan updates to a separate file or handle them
    else:
        logging.info("No orphan updates found.")

if __name__ == '__main__':
    find_orphan_updates()
