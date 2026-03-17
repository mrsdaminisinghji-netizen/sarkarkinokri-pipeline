
from datetime import datetime
import re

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

if __name__ == '__main__':
    print(f"'15-03-2024': {normalize_date('15-03-2024')}")
    print(f"'2024/03/15': {normalize_date('2024/03/15')}")
    print(f"'March 15, 2024': {normalize_date('March 15, 2024')}")
    print(f"'2024-03-15': {normalize_date('2024-03-15')}")
    print(f"'15-Mar-2024': {normalize_date('15-Mar-2024')}")
    print(f"'some text 15.03.2024 more text': {normalize_date('some text 15.03.2024 more text')}")
    print(f"'Invalid Date': {normalize_date('Invalid Date')}")
