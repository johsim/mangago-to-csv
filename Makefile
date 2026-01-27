PYTHON := uv run python
PYTEST := uv run pytest

.PHONY: test
test:
	$(PYTEST)

