.PHONY: dev install build up down logs restart clean

# ─── Development ──────────────────────────────────────────
# Install dependencies
install:
	pip install -r requirements.txt

# Start the development server with auto-reload
dev:
	uvicorn src.main:app --reload --port 8001

# ─── Production (Docker) ─────────────────────────────────
# Build the Docker image
build:
	docker compose build

# Start all services (app + milvus)
up:
	docker compose up -d

# Stop all services
down:
	docker compose down

# View logs
logs:
	docker compose logs -f app

# Restart the app service
restart:
	docker compose restart app

# Full cleanup (removes volumes too)
clean:
	docker compose down -v
