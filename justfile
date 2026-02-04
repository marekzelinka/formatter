test:
    uv run python -c "import formatter; print(formatter.format_file_size(3447099988))"

typecheck:
    uv run pyrefly check

lint:
    uv run ruff check --fix

format:
    uv run ruff format
