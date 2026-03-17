
import json
from pathlib import Path
from datetime import datetime

# ----------------------------
# CONFIG / PATHS
# ----------------------------
BASE_PATH = Path("/content/drive/MyDrive/sarkarkinokri-pipeline")
PIPELINE_STATE_FILE = BASE_PATH / "state/pipeline_state.json"

# ----------------------------
# STATE MANAGEMENT FUNCTIONS
# ----------------------------
def load_pipeline_state() -> dict:
    """Loads the entire pipeline state from the state file."""
    if PIPELINE_STATE_FILE.exists():
        with open(PIPELINE_STATE_FILE, "r") as f:
            return json.load(f)
    return {"last_run": None, "stage_progress": {}}

def save_pipeline_state(state: dict):
    """Saves the entire pipeline state to the state file."""
    PIPELINE_STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(PIPELINE_STATE_FILE, "w") as f:
        json.dump(state, f, indent=2)

def update_last_run_time():
    """Updates the last run timestamp of the pipeline."""
    state = load_pipeline_state()
    state["last_run"] = datetime.now().isoformat()
    save_pipeline_state(state)
    print(f"Pipeline last run time updated to: {state['last_run']}")

def get_stage_progress(stage_name: str) -> dict:
    """Retrieves the progress details for a specific stage."""
    state = load_pipeline_state()
    return state.get("stage_progress", {}).get(stage_name, {"status": "not_started", "timestamp": None})

def update_stage_progress(stage_name: str, status: str, details: dict = None):
    """Updates the progress and status of a pipeline stage."""
    state = load_pipeline_state()
    if "stage_progress" not in state:
        state["stage_progress"] = {}
    state["stage_progress"][stage_name] = {
        "status": status,
        "timestamp": datetime.now().isoformat(),
        "details": details
    }
    save_pipeline_state(state)
    print(f"Stage '{stage_name}' updated to status: '{status}'")

if __name__ == '__main__':
    # Example usage
    print("--- Pipeline State Manager Test ---")
    update_last_run_time()
    update_stage_progress("discovery", "completed", {"jobs_queued": 14})
    update_stage_progress("crawling", "in_progress", {"current_source": "example_portal"})
    
    current_state = load_pipeline_state()
    print("
Current Pipeline State:")
    print(json.dumps(current_state, indent=2))

    discovery_progress = get_stage_progress("discovery")
    print(f"
Discovery Stage Progress: {discovery_progress['status']} at {discovery_progress['timestamp']}")
