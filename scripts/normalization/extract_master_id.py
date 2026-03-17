
from hashlib import sha256

def extract_master_id(event):
    """Extract or generate a consistent master_id for an event."""
    if "master_id" in event and event["master_id"]:
        return event["master_id"]
    
    # Fallback to generate a new master_id if not present
    # Using title, link, and date for a more unique ID if available
    key_parts = [
        event.get("title", "unknown_title"),
        event.get("link", "unknown_link"),
        event.get("date", "unknown_date"),
        event.get("source_id", "unknown_source")
    ]
    raw_key = "|".join(key_parts).encode("utf-8")
    return sha256(raw_key).hexdigest()

if __name__ == '__main__':
    # Example usage
    sample_event = {
        "title": "Dummy Job Opening",
        "link": "http://example.com/job/123",
        "date": "2024-01-01",
        "source_id": "dummy_portal_1"
    }
    master_id = extract_master_id(sample_event)
    print(f"Generated Master ID: {master_id}")

    sample_event_with_id = {"master_id": "existing_id_123", "title": "Another Job"}
    master_id_existing = extract_master_id(sample_event_with_id)
    print(f"Master ID (existing): {master_id_existing}")
