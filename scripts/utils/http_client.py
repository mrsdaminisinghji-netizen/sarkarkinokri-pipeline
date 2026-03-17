
import requests
from time import sleep

def get(url, headers=None, timeout=30, retries=3, delay=5):
    for i in range(retries):
        try:
            r = requests.get(url, headers=headers, timeout=timeout)
            r.raise_for_status()
            return r
        except Exception as e:
            if i < retries - 1:
                sleep(delay)
            else:
                raise
