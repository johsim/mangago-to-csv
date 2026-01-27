from pathlib import Path
import csv
from datetime import datetime

import click

from parsing import extract_entries
from scraping import fetch_htmls


def output_csv(entries):
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"manga_export_{timestamp}.csv"

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["title", "series_url", "marked_at", "cover_url", "rating_1_5"],
        )
        writer.writeheader()
        for e in entries:
            writer.writerow(
                {
                    "title": e.title,
                    "series_url": e.series_url,
                    "marked_at": e.marked_at or "",
                    "cover_url": e.cover_url or "",
                    "rating_1_5": "" if e.rating_1_5 is None else e.rating_1_5,
                }
            )

    click.echo(f"CSV written to {filename}")


def print_pretty(entries):
    for e in entries:
        click.echo(
            f"{e.title}\n"
            f"  series: {e.series_url}\n"
            f"  marked: {e.marked_at or ''}\n"
            f"  cover:  {e.cover_url or ''}\n"
            f"  rating: {(str(e.rating_1_5) if e.rating_1_5 is not None else '')}"
            f"{(' (' + e.rating_label + ')') if e.rating_label else ''}\n"
        )


@click.command(help="Scrape manga titles from a Mangago list page.")
@click.option("--url", help="URL to scrape")
@click.option(
    "--html-file",
    type=click.Path(exists=True, dir_okay=False, path_type=Path),
    default=None,
    help="Parse titles from a local HTML file instead of fetching a URL (e.g. scraping.html)",
)
@click.option(
    "--format",
    "output_format",
    type=click.Choice(["pretty", "csv"], case_sensitive=False),
    default="pretty",
    show_default=True,
    help="Output format.",
)
def main(url: str, html_file: Path | None, output_format: str) -> None:
    if html_file is not None:
        htmls = [html_file.read_text(encoding="utf-8", errors="replace")]
    else:
        htmls = fetch_htmls(url)

    entries = []
    for html in htmls:
        entries.extend(extract_entries(html))

    if output_format.lower() == "csv":
        output_csv(entries)
        return

    print_pretty(entries)


if __name__ == "__main__":
    main()
