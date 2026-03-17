
# Sarkarkinokri Pipeline
# Script: path_manager.py
# Stage: Utilities
# Purpose: Centralized path management for all pipeline stages

from pathlib import Path

# --------------------------------------------------
# PIPELINE ROOT
# --------------------------------------------------

ROOT = Path("/content/drive/MyDrive/sarkarkinokri-pipeline")

# --------------------------------------------------
# CONFIGS
# --------------------------------------------------

CONFIGS = ROOT / "configs"

PIPELINE_CONFIG = CONFIGS / "pipeline_config.json"
STAGE_DICTIONARY = CONFIGS / "stage_dictionary.json"
UPDATE_DICTIONARY = CONFIGS / "update_dictionary.json"

# --------------------------------------------------
# SOURCE REGISTRY
# --------------------------------------------------

SOURCES = ROOT / "sources"
SOURCE_REGISTRY = SOURCES / "source_registry.json"

# --------------------------------------------------
# RAW DATA STORAGE
# --------------------------------------------------

RAW_SOURCES = ROOT / "raw_sources"
RAW_PORTALS = RAW_SOURCES / "portals"
RAW_RSS = RAW_SOURCES / "rss"
RAW_PDF = RAW_SOURCES / "pdf"
RAW_API = RAW_SOURCES / "api"

# --------------------------------------------------
# PARSED DATA
# --------------------------------------------------

PARSED_DATA = ROOT / "parsed_data"

# --------------------------------------------------
# NORMALIZED DATA
# --------------------------------------------------

NORMALIZED_DATA = ROOT / "normalized_data"

# --------------------------------------------------
# VALIDATED DATA
# --------------------------------------------------

VALIDATED_DATA = ROOT / "validated_data"

# --------------------------------------------------
# SITE EXPORT DATA
# --------------------------------------------------

SITE_DATA = ROOT / "site_data"
SITE_JSON = SITE_DATA / "data"

SITE_EVENTS = SITE_JSON / "events"
SITE_DAILYPOST = SITE_JSON / "dailypost"

# --------------------------------------------------
# QUEUES
# --------------------------------------------------

QUEUE = ROOT / "queue"

CRAWL_QUEUE = QUEUE / "crawl_queue.json"
PARSE_QUEUE = QUEUE / "parse_queue.json"

# --------------------------------------------------
# PIPELINE STATE
# --------------------------------------------------

STATE = ROOT / "state"

CRAWL_STATE = STATE / "crawl_state.json"
HASH_REGISTRY = STATE / "hash_registry.json"
PROCESSED_EVENTS = STATE / "processed_events.json"

# --------------------------------------------------
# LOGS
# --------------------------------------------------

LOGS = ROOT / "logs"

# --------------------------------------------------
# UTILITY FUNCTION
# --------------------------------------------------

def ensure_directories():
    """
    Ensure all important directories exist.
    This prevents pipeline crashes.
    """

    dirs = [
        RAW_SOURCES,
        RAW_PORTALS,
        RAW_RSS,
        RAW_PDF,
        RAW_API,
        PARSED_DATA,
        NORMALIZED_DATA,
        VALIDATED_DATA,
        SITE_DATA,
        SITE_JSON,
        SITE_EVENTS,
        SITE_DAILYPOST,
        QUEUE,
        STATE,
        LOGS
    ]

    for d in dirs:
        d.mkdir(parents=True, exist_ok=True)

    print("Pipeline directories ensured.")
