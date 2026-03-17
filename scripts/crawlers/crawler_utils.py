
import time
from pathlib import Path
from scripts.utils.hash_utils import get_hash

def retry(func, retries=3, delay=5, *args, **kwargs):
    for i in range(retries):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            if i < retries - 1:
                time.sleep(delay)
            else:
                raise

def compute_file_hash(file_path: Path):
    if not file_path.exists():
        return None
    return get_hash(file_path.read_text())
