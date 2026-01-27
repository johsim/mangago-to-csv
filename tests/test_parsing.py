from parsing import extract_entries


def test_extract_entries_happy_path() -> None:
    html = """
    <html>
    <title>Title</title>
    <body>
    <div class="content">
    <div class="manga">
    <h3 class="title"><a href="https://www.link.to.manga/">Manga Title</a></h3>
    <div class="status">
    <div class="status-rate">
    <div>2025-01-01 00:00:00 marked</div>
    </div>
    <div class="stars9" alt="Really like it" title="Really like it">
    <div class="stars9" style="width:44px;"></div>
    </div>
    </div>
    </div>
    </div>
    </div>
    """
    entries = extract_entries(html)
    assert len(entries) == 1
    assert entries[0].title == "Manga Title"
    assert entries[0].series_url == "https://www.link.to.manga/"
