import os
import pytest
from fastapi.testclient import TestClient
from app import app  # Assuming your FastAPI app is in app.py

client = TestClient(app)

def test_order_processing():
    response = client.post("/workflows/order-processing/1")
    assert response.status_code == 200
    assert response.json() == {"message": "Order processing started"}

def test_order_status():
    response = client.get("/workflows/order/1/status")
    assert response.status_code == 200
    assert "status" in response.json()

def test_cancel_order():
    response = client.post("/workflows/order/1/cancel")
    assert response.status_code == 200
    assert response.json() == {"message": "Order processing cancelled"}

def test_create_notification_campaign():
    response = client.post("/campaigns/notifications/create", json={"title": "Test Campaign"})
    assert response.status_code == 201
    assert "campaign_id" in response.json()

def test_campaign_status():
    response = client.get("/campaigns/1/status")
    assert response.status_code == 200
    assert "status" in response.json()

def test_generate_report():
    response = client.post("/analytics/generate-report/daily")
    assert response.status_code == 200
    assert "report" in response.json()

def test_pipeline_status():
    response = client.get("/analytics/pipeline-status")
    assert response.status_code == 200
    assert "health" in response.json()

def test_trigger_ml_training():
    response = client.post("/analytics/ml-training/trigger")
    assert response.status_code == 200
    assert response.json() == {"message": "ML training triggered"}

def test_worker_health():
    response = client.get("/celery/workers/health")
    assert response.status_code == 200
    assert "workers" in response.json()

def test_queue_metrics():
    response = client.get("/celery/queues/metrics")
    assert response.status_code == 200
    assert "metrics" in response.json()

def test_failed_tasks():
    response = client.get("/celery/tasks/failed")
    assert response.status_code == 200
    assert "failed_tasks" in response.json()

def test_scale_workers():
    response = client.post("/celery/workers/scale/orders")
    assert response.status_code == 200
    assert response.json() == {"message": "Workers scaled for orders queue"}