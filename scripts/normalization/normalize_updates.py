
def normalize_updates(update_text):
    update_text = (update_text or "").lower()
    mapping = {
        "exam_city": ["exam city", "city of examination"],
        "correction_window": ["correction window", "application correction"],
        "post_preference": ["post preference", "preference filling"]
    }
    for key, synonyms in mapping.items():
        if any(syn in update_text for syn in synonyms):
            return key
    return "other_update"

if __name__ == '__main__':
    print(f"'Exam City': {normalize_updates('Exam City')}")
    print(f"'Application Correction Window': {normalize_updates('Application Correction Window')}")
    print(f"'Post Preference Filling': {normalize_updates('Post Preference Filling')}")
    print(f"'New Notification': {normalize_updates('New Notification')}")
