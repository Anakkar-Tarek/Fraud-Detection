.PHONY: install data eda train tune evaluate test docker-build docker-run load-test deploy clean

install:
	poetry install

data:
	poetry run python -m src.data.loader

eda:
	poetry run jupyter notebook notebooks/01_eda.ipynb

train:
	poetry run python scripts/train_pipeline.py --model xgboost

tune:
	poetry run python scripts/train_pipeline.py --model xgboost --tune --trials 100

evaluate:
	poetry run python -m src.models.evaluate

test:
	poetry run pytest tests/ -v --cov=src --cov-report=html

format:
	poetry run black src/ service/ tests/
	poetry run flake8 src/ service/ tests/

docker-build:
	docker build -f Dockerfile.api -t fraud-detection-api:latest .

docker-run:
	docker-compose up -d

docker-stop:
	docker-compose down

docker-logs:
	docker-compose logs -f api

load-test:
	poetry run python scripts/load_test.py --users 100 --duration 60

deploy:
	bash scripts/deploy.sh

clean:
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name .pytest_cache -exec rm -rf {} + 2>/dev/null || true
	rm -rf htmlcov/ .coverage
	rm -rf dist/ build/ *.egg-info

help:
	@echo "Available commands:"
	@echo "  make install       - Install dependencies"
	@echo "  make data          - Download and prepare data"
	@echo "  make train         - Train models"
	@echo "  make tune          - Hyperparameter tuning"
	@echo "  make evaluate      - Evaluate model performance"
	@echo "  make test          - Run tests"
	@echo "  make docker-build  - Build Docker image"
	@echo "  make docker-run    - Start services with Docker Compose"
	@echo "  make load-test     - Run load testing"
	@echo "  make deploy        - Deploy to cloud"
