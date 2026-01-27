from dataclasses import dataclass
from bs4 import BeautifulSoup
import re

RATING_TEXT_TO_1_5: dict[str, int] = {
    "Dislike it": 1,
    "It's ok": 2,
    "Like it": 3,
    "Really like it": 4,
    "It's amazing": 5,
}


@dataclass(frozen=True)
class MangaEntry:
    title: str
    series_url: str
    marked_at: str | None
    cover_url: str | None
    rating_1_5: int | None
    rating_label: str | None


def extract_titles(html: str) -> list[str]:
    soup = BeautifulSoup(html, "html.parser")
    titles: list[str] = []

    # Each manga entry looks like:
    # <div class="content">
    #   <div class="manga"> ... <h3 class="title"><a>Title</a></h3> ...
    for a in soup.select("div.content div.manga h3.title > a"):
        title = a.get_text(strip=True)
        if title:
            titles.append(title)

    return titles


def _parse_marked_at(manga_div) -> str | None:
    # Example: "2025-11-17 21:05 marked"
    text = manga_div.get_text(" ", strip=True)
    m = re.search(r"(\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2})\s+marked", text)
    return m.group(1) if m else None


def _parse_rating(manga_div) -> tuple[int | None, str | None]:
    # The rating widget appears as e.g.:
    # <div class="stars9" ... alt="Really like it" title="Really like it">
    #   <div class="stars9" ... style="width:44px;..."></div>
    # </div>
    stars = manga_div.select_one(
        ".status-rate .stars9[alt], .status-rate .stars9[title]"
    )
    if not stars:
        return None, None

    label = (stars.get("alt") or stars.get("title") or "").strip() or None
    if label in RATING_TEXT_TO_1_5:
        return RATING_TEXT_TO_1_5[label], label

    # Fallback: infer from inner bar width if present (observed 33px≈3, 44px≈4, 55px≈5).
    inner = stars.select_one(".stars9[style]")
    if inner and inner.get("style"):
        m = re.search(r"width\s*:\s*(\d+)px", inner["style"])
        if m:
            width = int(m.group(1))
            guess = max(1, min(5, round(width / 11)))
            return guess, label

    return None, label


def extract_entries(html: str) -> list[MangaEntry]:
    soup = BeautifulSoup(html, "html.parser")
    entries: list[MangaEntry] = []

    print(soup.title.string)

    for manga in soup.select("div.content div.manga"):
        a = manga.select_one("h3.title > a[href]")
        if not a:
            continue
        title = a.get_text(strip=True)
        series_url = a["href"]

        img = manga.select_one(".cover a[href] img")
        cover_url = None
        if img:
            cover_url = (img.get("data-src") or img.get("src") or "").strip() or None

        marked_at = _parse_marked_at(manga)
        rating_1_5, rating_label = _parse_rating(manga)

        entries.append(
            MangaEntry(
                title=title,
                series_url=series_url,
                marked_at=marked_at,
                cover_url=cover_url,
                rating_1_5=rating_1_5,
                rating_label=rating_label,
            )
        )

    return entries
