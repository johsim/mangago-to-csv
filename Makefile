PYTHON := uv run python
PYTEST := uv run pytest

.PHONY: test
test:
	uv run black .
	uv run ruff check --fix .
	$(PYTEST)

run:
	$(PYTHON) main.py

run-html:
	$(PYTHON) main.py --html-file scraping.html

run-csv:
	$(PYTHON) main.py --format csv