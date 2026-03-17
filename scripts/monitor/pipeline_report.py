
import json
from pathlib import Path

# -----------------------------
# CONFIG / PATHS
# -----------------------------
BASE_PATH = Path(__file__).parent.parent.parent
FOLDERS = {
    "scripts": BASE_PATH / "scripts",
    "sources": BASE_PATH / "sources",
    "queue": BASE_PATH / "queue",
    "data_events": BASE_PATH / "site_data" / "data" / "events",
    "data_jobs": BASE_PATH / "site_data" / "data" / "jobsdata",
    "data_dailypost": BASE_PATH / "site_data" / "data" / "dailyposts",
    "static_portals": BASE_PATH / "site_data" / "data" / "staticportals.json",
    "important_links": BASE_PATH / "site_data" / "data" / "importantlinks.json",
    "index": BASE_PATH / "site_data" / "index.json"
}

SCRIPTS_LIST = [
    "setup_pipeline.py",
    "utils/path_manager.py",
    "utils/config_loader.py",
    "utils/state_manager.py",
    "utils/hash_utils.py",
    "utils/http_client.py",
    "validate_pipeline_tree.py",
    "discovery/build_source_queue.py",
    "discovery/source_registry_validator.py",
    "crawlers/run_crawlers.py",
    "crawlers/portal_crawler.py",
    "crawlers/rss_crawler.py",
    "crawlers/pdf_crawler.py",
    "crawlers/crawler_utils.py",
    "raw_store_manager.py",
    "parsers/parser_engine.py",
    "parsers/parse_portal.py",
    "parsers/parse_rss.py",
    "parsers/parse_pdf.py",
    "parsers/parse_api.py",
    "normalization/extract_master_id.py",
    "normalization/normalize_stage.py",
    "normalization/normalize_updates.py",
    "normalization/normalize_dates.py",
    "normalization/normalize_urls.py",
    "validation/schema_validator.py",
    "validation/dedupe_events.py",
    "validation/integrity_checker.py",
    "export/build_events_json.py",
    "export/build_dailypost_json.py",
    "export/build_index_json.py",
    "export/build_search_index.py",
    "monitor/pipeline_report.py",
    "monitor/error_tracker.py",
    "monitor/performance_metrics.py",
    "run_pipeline.py",
    "scheduler.py",
    "retry_failed_stage.py",
    "orphan_update_handler.py",
    "pipeline_state_manager.py"
]

# -----------------------------
# SCRIPT AVAILABILITY
# -----------------------------
print("=== Pipeline Script Status ===
")
scripts_present = 0
for s in SCRIPTS_LIST:
    path = BASE_PATH / "scripts" / s
    if path.exists():
        status = "✅ Exists"
        scripts_present += 1
    else:
        status = "❌ Missing"
    print(f"{s}: {status}")
print(f"
Scripts present: {scripts_present}/{len(SCRIPTS_LIST)}
")

# -----------------------------
# FOLDER STATUS
# -----------------------------
print("=== Folder / JSON Status ===
")
for name, path in FOLDERS.items():
    if path.exists():
        if path.is_file():
            print(f"{name}: ✅ File exists")
        else:
            print(f"{name}: ✅ Folder exists, items: {len(list(path.glob('*')))}")
    else:
        print(f"{name}: ❌ Missing")

# -----------------------------
# QUEUES STATUS
# -----------------------------
crawl_queue_file = FOLDERS["queue"] / "crawl_queue.json"
parse_queue_file = FOLDERS["queue"] / "parse_queue.json"

def queue_status(f):
    if f.exists():
        try:
            with open(f) as jf:
                q = json.load(jf)
            return f"✅ Exists, jobs: {len(q)}"
        except Exception as e:
            return f"❌ Failed to load: {e}"
    return "❌ Missing"

print(f"
Crawl queue: {queue_status(crawl_queue_file)}")
print(f"Parse queue: {queue_status(parse_queue_file)}")

# -----------------------------
# DATA FILE COUNTS
# -----------------------------
def count_json(folder):
    if folder.exists() and folder.is_dir():
        return len(list(folder.glob("*.json")))
    return 0

events_count = count_json(FOLDERS["data_events"])
jobs_count = count_json(FOLDERS["data_jobs"])
dailypost_count = count_json(FOLDERS["data_dailypost"])

print(f"
Events JSONs: {events_count}")
print(f"Jobsdata JSONs: {jobs_count}")
print(f"Dailyposts JSONs: {dailypost_count}")

# -----------------------------
# MANIFEST / INDEX.JSON
# -----------------------------
if FOLDERS["index"].exists():
    try:
        with open(FOLDERS["index"]) as f:
            manifest = json.load(f)
        entries_count = len(manifest.get("entries", []))
        print(f"
Index/Manifest JSON: ✅ Exists, entries: {entries_count}")
    except Exception as e:
        print(f"Index/Manifest JSON: ❌ Failed to load: {e}")
else:
    print("
Index/Manifest JSON: ❌ Missing")

# -----------------------------
# STATIC FILES
# -----------------------------
for f in ["static_portals", "important_links"]:
    path = FOLDERS[f]
    if path.exists():
        print(f"{f}: ✅ Exists")
    else:
        print(f"{f}: ❌ Missing")

print("
=== Pipeline Monitoring Complete ===")
