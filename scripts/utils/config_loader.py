
import json
from pathlib import Path

# Define BASE_PATH explicitly for Colab environment
BASE_PATH = Path("/content/drive/MyDrive/sarkarkinokri-pipeline")
CONFIG_FILE = BASE_PATH / "configs/pipeline_config.json"

def load_config():
    if not CONFIG_FILE.exists():
        raise FileNotFoundError(f"Config file missing: {CONFIG_FILE}")
    with open(CONFIG_FILE) as f:
        return json.load(f)
