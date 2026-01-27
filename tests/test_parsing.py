from parsing import extract_entries


def test_extract_entries_happy_path() -> None:
    html = """
    <html>
    <title>Title</title>
    <body>
    <div class="content">
    <div class="manga">
    <div class="cover">
        <a href="https://www.link.to.manga/">
            <img src="https://www.mysite.com/cover.jpg" />
        </a>
    </div>
    <h3 class="title"><a href="https://www.link.to.manga/">Manga Title</a></h3>
    <div class="status">
    <div class="status-rate">
    <div>2025-01-01 00:00 marked</div>
    <div class="stars9" alt="Really like it" title="Really like it">
      <div class="stars9" style="width:44px;"></div>
    </div>
    </div>
    </div>
    </div>
    </div>
    </body>
    </html>
    """
    entries = extract_entries(html)
    assert len(entries) == 1
    e = entries[0]
    assert e.title == "Manga Title"
    assert e.series_url == "https://www.link.to.manga/"
    assert e.marked_at == "2025-01-01 00:00"
    assert e.cover_url == "https://www.mysite.com/cover.jpg"
    assert e.rating_1_5 == 4
    assert e.rating_label == "Really like it"
