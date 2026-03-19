.PHONY: install up down run test lint format migrate

install:
	poetry install

up:
	docker-compose up -d

down:
	docker-compose down

run:
	poetry run python -m uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload

test:
	APP_ENV=test poetry run pytest -v

lint:
	poetry run ruff check src/ tests/

format:
	poetry run ruff format src/ tests/

migrate:
	APP_ENV=$(env) poetry run alembic upgrade head