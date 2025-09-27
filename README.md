# Network Planning

Network Planning — a small FastAPI service and React frontend scaffold for SAL (beer manufacturer) network planning.

This repository contains a minimal Python backend scaffold (FastAPI) with example endpoints for wholesalers, warehouses, and production facilities. It uses SQLite for simple persistence and includes Dockerfile and local dev scripts.

How to run locally (Python):

1. Create and activate a virtual environment
   python -m venv .venv; .venv\Scripts\Activate
2. Install dependencies
   pip install -r requirements.txt
3. Run the app
   uvicorn server.main:app --reload --host 0.0.0.0 --port 8000

API endpoints:
- GET /api/wholesalers
- GET /api/warehouses
- GET /api/production

