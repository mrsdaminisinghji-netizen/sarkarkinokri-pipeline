
import json
from pathlib import Path

# Explicitly define BASE_PATH for Colab environment
BASE_PATH = Path("/content/drive/MyDrive/sarkarkinokri-pipeline")
SRC_FILE = BASE_PATH / "sources/source_registry.json"

def validate_sources():
    if not SRC_FILE.exists():
        raise FileNotFoundError("Source registry missing")
    with open(SRC_FILE) as f:
        sources = json.load(f).get("sources", [])
    ids = set()
    for s in sources:
        # Ensure 'id' key exists before accessing it
        source_id = s.get("id")
        if source_id and source_id in ids:
            print(f"Duplicate source ID: {source_id}")
        if source_id:
            ids.add(source_id)
    print(f"{len(sources)} sources validated")

# Example usage if run directly (optional)
if __name__ == "__main__":
    validate_sources()
