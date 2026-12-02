install:
	uv sync --locked

format:
	uv run black mylib cli api gui tests modal_app.py gui_app.py

format-check:
	uv run black --check mylib cli api gui tests modal_app.py gui_app.py

lint:
	uv run pylint --disable=R,C mylib cli api gui tests modal_app.py gui_app.py

test:
	uv run pytest -v --cov=mylib --cov=cli --cov=api --cov=gui --cov-fail-under=80

run-api:
	uv run python -m api.api

refactor: format lint

all: install format-check lint test
