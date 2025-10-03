.PHONY: help build up down migrate superuser lint test

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

build: ## Build containers
	docker compose build

up: ## Start all services
	docker compose up -d

down: ## Stop all services
	docker compose down

migrate: ## Run migrations
	docker compose exec web /app/.venv/bin/python manage.py migrate

superuser: ## Create superuser
	docker compose exec web /app/.venv/bin/python manage.py createsuperuser

seed: ## Seed initial RSS feeds
	docker compose exec web /app/.venv/bin/python manage.py seed_feeds

lint: ## Run ruff + black
	poetry run ruff check .
	poetry run black --check .

test: ## Run pytest
	poetry run pytest

pre-commit: ## Install and run pre-commit
	poetry run pre-commit install
	poetry run pre-commit run --all-files
