PYTHON := uv run python
PYTEST := uv run pytest

.PHONY: test
test:
	uv run black .
	uv run ruff check --fix .
	$(PYTEST)

run:
	$(PYTHON) src/main.py

run-html:
	$(PYTHON) src/main.py --html-file scraping.html

run-csv:
	$(PYTHON) src/main.py --format csv