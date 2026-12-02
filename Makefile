install:
	uv sync --locked

format:
	uv run black mylib cli api tests

format-check:
	uv run black --check mylib cli api tests

lint:
	uv run pylint --disable=R,C mylib cli api tests

test:
	uv run pytest -v --cov=mylib --cov=cli --cov=api --cov-fail-under=80

run-api:
	uv run python -m api.api

refactor: format lint

all: install format-check lint test