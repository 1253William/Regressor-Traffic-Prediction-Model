# Regressor-Traffic-Prediction-Model
Traffic Congestion Prediction Model

This repo hosts a small FastAPI microservice that serves predictions from a traffic congestion model.

## Quickstart (local)
1. pip install -r requirements.txt
2. place `traffic_congestion_model.json` in project root
3. uvicorn app.main:app --reload --port 8000
