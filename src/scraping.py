import requests
from typing import List
from urllib.parse import urljoin
from bs4 import BeautifulSoup

def fetch_html(url: str) -> str:
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                      "AppleWebKit/537.36 (KHTML, like Gecko) "
                      "Chrome/120.0.0.0 Safari/537.36",
        "Accept-Language": "en-US,en;q=0.9",
    }
    resp = requests.get(url, headers=headers, timeout=30)
    resp.raise_for_status()
    return resp.text

def fetch_htmls(url: str) -> list[str]:
    """
    Fetch the content of a URL as a list of HTML strings from all paginated pages.
    """
    first_html = fetch_html(url)
    page_urls = get_pagination_urls(first_html, url)
    htmls = [first_html]

    # Avoid duplicates and preserve order, always start from base_url
    urls_seen = set()
    urls_seen.add(url)

    page_links = []
    for u in page_urls:
        if u not in urls_seen:
            urls_seen.add(u)
            page_links.append(u)

    for u in page_links:
        htmls.append(fetch_html(u))

    return htmls

def get_pagination_urls(html: str, base_url: str) -> List[str]:
   return []