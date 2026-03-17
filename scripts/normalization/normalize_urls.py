
from urllib.parse import urlparse, urljoin

def normalize_url(url: str, base_url=None) -> str:
    """Ensure URL is absolute and clean."""
    if not url:
        return ""
    url = url.strip()
    if base_url and not urlparse(url).netloc:
        url = urljoin(base_url, url)
    # Remove common trailing characters/sections that don't affect uniqueness
    url = url.rstrip('/')
    return url

if __name__ == '__main__':
    print(f"'  http://example.com/path/ ': {normalize_url('  http://example.com/path/ ')}")
    print(f"'/relative/path': {normalize_url('/relative/path', 'http://example.com')}")
    print(f"'  https://test.org/page.html?a=1&b=2/ ': {normalize_url('  https://test.org/page.html?a=1&b=2/ ')}")
    print(f"'': {normalize_url('')}")
