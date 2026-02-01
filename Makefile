lint:
	poetry run ruff check . --config=pyproject.toml --fix

test:
	poetry run pytest -vv -p no:warnings

api:
	poetry run uvicorn src.main:app --reload
