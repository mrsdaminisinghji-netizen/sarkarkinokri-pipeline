
from pathlib import Path
import json
import time

BASE_PATH = Path("/content/drive/MyDrive/sarkarkinokri-pipeline")
RAW_PATH = BASE_PATH / "data/raw"

def save_raw(master_id, source_type, content):
    target_folder = RAW_PATH / source_type
    target_folder.mkdir(parents=True, exist_ok=True)
    timestamp = int(time.time())
    file_path = target_folder / f"{master_id}_{timestamp}.json"
    with open(file_path, "w") as f:
        json.dump(content, f, indent=2)
    return file_path
