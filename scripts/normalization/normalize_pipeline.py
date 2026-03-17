
import json
import logging
from pathlib import Path
from datetime import datetime
import re
import difflib

# ----------------------------
# CONFIG / PATHS
# ----------------------------
BASE_PATH = Path("/content/drive/MyDrive/sarkarkinokri-pipeline")
PARSED_PATH = BASE_PATH / "parsed_data"
NORMALIZED_PATH = BASE_PATH / "normalized_data"
NORMALIZED_PATH.mkdir(parents=True, exist_ok=True)

# ----------------------------
# HELPER FUNCTIONS
# ----------------------------

def extract_master_id(event):
    """Extract or generate a consistent master_id"""
    if "master_id" in event:
        return event["master_id"]
    # fallback: use first 30 chars of title + hash
    key = event.get("title") or event.get("label") or "unknown"
    return key.lower().replace(" ", "-")[:30]

def normalize_stage(stage_text):
    """Normalize lifecycle stage"""
    stage_text = (stage_text or "").lower()
    mapping = {
        "jobs": ["job", "notification", "recruitment"],
        "admit": ["admit", "call letter"],
        "answer": ["answer", "key", "solution"],
        "result": ["result", "score", "merit"],
        "interview": ["interview", "skill test", "pet", "cbt"],
        "dv": ["document", "verification", "dv"]
    }
    for key, synonyms in mapping.items():
        if any(syn in stage_text for syn in synonyms):
            return key
    return "jobs"

def normalize_date(date_str):
    """Convert any date format to YYYY-MM-DD"""
    if not date_str:
        return None
    date_str = date_str.strip()
    for fmt in ("%d-%m-%Y", "%d/%m/%Y", "%Y-%m-%d", "%d %B %Y", "%d %b %Y"):
        try:
            return datetime.strptime(date_str, fmt).strftime("%Y-%m-%d")
        except Exception:
            continue
    # fallback: try extracting numbers
    match = re.search(r"(\d{1,2})[^\d]?(\d{1,2})[^\d]?(\d{4})", date_str)
    if match:
        day, month, year = match.groups()
        return f"{int(year):04d}-{int(month):02d}-{int(day):02d}"
    return date_str

def normalize_url(url):
    """Ensure absolute URL and remove trailing slashes"""
    if not url:
        return None
    url = url.strip()
    if not url.startswith("http"):
        url = "https://" + url
    return url.rstrip("/")

def fuzzy_match(text, choices, threshold=0.8):
    """Return best match from choices using similarity ratio"""
    if not text or not choices:
        return text
    match = difflib.get_close_matches(text, choices, n=1, cutoff=threshold)
    return match[0] if match else text

def normalize_event(event, all_categories=None):
    """Normalize a single event"""
    event["master_id"] = extract_master_id(event)
    event["stage"] = normalize_stage(event.get("stage"))

    # Normalize dates in short_timeline
    if "short_timeline" in event:
        for item in event["short_timeline"]:
            item["date"] = normalize_date(item.get("date"))

    # Normalize events' start/end dates
    if "events" in event:
        for ev in event["events"]:
            ev["start_date"] = normalize_date(ev.get("start_date"))
            ev["end_date"] = normalize_date(ev.get("end_date"))
            # normalize URLs
            ev["url"] = normalize_url(ev.get("url"))
            ev["official_event_url"] = normalize_url(ev.get("official_event_url"))
            ev["official_site"] = normalize_url(ev.get("official_site"))
            # fuzzy match category if provided
            if all_categories and "category" in ev:
                ev["category"] = fuzzy_match(ev["category"], all_categories)

    # Normalize top-level URLs
    event["official_site"] = normalize_url(event.get("official_site"))

    return event

# -----------------------------
# MAIN NORMALIZATION LOOP
# -----------------------------
def normalize_pipeline(parsed_folder=None, output_folder=None):
    parsed_folder = parsed_folder or PARSED_PATH
    output_folder = output_folder or NORMALIZED_PATH

    all_files = list(parsed_folder.glob("**/*.json"))
    print(f"Found {len(all_files)} parsed JSON files to normalize")

    # Predefined category list for fuzzy matching
    category_choices = ["Railways", "SSC", "UPSC", "Banking", "State Govt", "All India"]

    for file in all_files:
        with open(file) as f:
            try:
                data = json.load(f)
            except Exception as e:
                print(f"Failed to read {file}: {e}")
                continue

        # Check if list of events or dict
        if isinstance(data, list):
            normalized_data = [normalize_event(ev, category_choices) for ev in data]
        elif isinstance(data, dict):
            normalized_data = {k: normalize_event(v, category_choices) for k, v in data.items()}
        else:
            print(f"Unknown data structure in {file}")
            continue

        # Save normalized JSON
        relative_path = file.relative_to(parsed_folder)
        out_file = output_folder / relative_path
        out_file.parent.mkdir(parents=True, exist_ok=True)
        with open(out_file, "w") as f:
            json.dump(normalized_data, f, indent=2)
        print(f"Normalized: {file} → {out_file}")

# -----------------------------
# EXECUTION
# -----------------------------
if __name__ == "__main__":
    normalize_pipeline()
