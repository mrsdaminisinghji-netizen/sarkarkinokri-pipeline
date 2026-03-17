
#!/usr/bin/env python3
import os, json
from pathlib import Path
from datetime import datetime

ROOT = Path("/content/drive/MyDrive/sarkarkinokri-pipeline")

FOLDERS = [
"configs","sources","schemas","state",
"cache/html_cache","cache/api_cache","queue",
"raw_sources/portal_notice","raw_sources/recruitment_page",
"raw_sources/rss_feed","raw_sources/pdf_notice",
"raw_sources/press_release","raw_sources/metadata",
"parsed_data/portal_notice","parsed_data/recruitment_page",
"parsed_data/rss_feed","parsed_data/pdf_notice",
"normalized_data/lifecycle","normalized_data/updates",
"validated_data/lifecycle","validated_data/updates",
"site_data/data/events","site_data/data/dailypost",
"scripts/crawlers","scripts/parsers","scripts/normalization",
"scripts/validation","scripts/export",
"logs","tests/sample_pages","tests/sample_json","docs"
]

FILES = {
"configs/pipeline_config.json":{
"pipeline_name":"sarkarkinokri",
"created":datetime.utcnow().isoformat(),
"version":"1.0"
},

"sources/source_registry.json":{
"sources":[]
},

"state/crawl_state.json":{
"last_run":None,
"sources":{}
},

"queue/crawl_queue.json":[],
"queue/parse_queue.json":[],

"logs/crawler.log":"",
"logs/parser.log":""
}

def create_folders():
    for folder in FOLDERS:
        path = ROOT / folder
        path.mkdir(parents=True, exist_ok=True)

def create_files():
    for file_path, content in FILES.items():
        path = ROOT / file_path
        if not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            with open(path,"w") as f:
                json.dump(content,f,indent=2)

def main():
    print("Setting up pipeline...")
    create_folders()
    create_files()
    print("Pipeline ready")

if __name__ == "__main__":
    main()
