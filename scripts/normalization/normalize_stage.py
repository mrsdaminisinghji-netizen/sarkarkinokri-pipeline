
def normalize_stage(stage_text):
    stage_text = (stage_text or "").lower()
    mapping = {
        "jobs": ["job", "notification", "recruitment"],
        "admit": ["admit", "call letter", "hall ticket"],
        "answer": ["answer", "key", "solution"],
        "result": ["result", "score", "merit"],
        "interview": ["interview", "skill test", "pet", "cbt"],
        "dv": ["document", "verification", "dv"]
    }
    for key, synonyms in mapping.items():
        if any(syn in stage_text for syn in synonyms):
            return key
    return "jobs"

if __name__ == '__main__':
    print(f"'Job Notification': {normalize_stage('Job Notification')}")
    print(f"'Admit Card': {normalize_stage('Admit Card')}")
    print(f"'Result': {normalize_stage('Result')}")
    print(f"'Interview Schedule': {normalize_stage('Interview Schedule')}")
    print(f"'Document Verification': {normalize_stage('Document Verification')}")
    print(f"'Unknown Stage': {normalize_stage('Unknown Stage')}")
