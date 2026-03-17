
import json
from pathlib import Path

BASE_PATH = Path("/content/drive/MyDrive/sarkarkinokri-pipeline")
STATE_FILE = BASE_PATH / "state/pipeline_state.json"

def load_state():
    if STATE_FILE.exists():
        with open(STATE_FILE) as f:
            return json.load(f)
    return {}

def save_state(state: dict):
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(STATE_FILE, "w") as f:
        json.dump(state, f, indent=2)
