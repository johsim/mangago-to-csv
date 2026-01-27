import requests
from urllib.parse import urlparse, parse_qs, urlencode, urlunparse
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
    soup = BeautifulSoup(first_html, "html.parser")

    # Extract total number of pages from pagination div
    pagination_div = soup.select_one("div.pagination[total]")
    if not pagination_div:
        # No pagination found, return only the first page
        return [first_html]

    total_pages = int(pagination_div.get("total", 1))
    if total_pages <= 1:
        return [first_html]

    # Parse the base URL and construct page URLs
    parsed = urlparse(url)
    query_params = parse_qs(parsed.query)

    htmls = [first_html]  # Already fetched the first page

    # Fetch remaining pages (2 to total_pages)
    for page_num in range(2, total_pages + 1):
        query_params["page"] = [str(page_num)]
        new_query = urlencode(query_params, doseq=True)
        page_url = urlunparse(
            (
                parsed.scheme,
                parsed.netloc,
                parsed.path,
                parsed.params,
                new_query,
                parsed.fragment,
            )
        )
        page_html = fetch_html(page_url)
        htmls.append(page_html)

    return htmls
