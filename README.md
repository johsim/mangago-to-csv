# MangaGo to CSV

Script that takes an URL from MangaGo and creates a CSV file to be uploaded to Google Sheets etc.

Used for saving history of all the Mangas one has read

## Prerequisites

* direnv
* uv

Tested on Mac

## To run

```sh
uv run python src/main.py  --format csv --url <url-to-path>
```

## To Test

```sh
make test
```