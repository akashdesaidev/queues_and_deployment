import pytest
from fastapi.testclient import TestClient
from app import app  # Assuming your FastAPI app is in app.py
from celery.result import AsyncResult
from celery import current_app as celery_app

client = TestClient(app)

@pytest.fixture
def sample_restaurant_data():
    return {
        "name": "Test Restaurant",
        "location": "123 Test St",
        "menu": [
            {"item": "Pizza", "price": 10.99},
            {"item": "Pasta", "price": 8.99}
        ]
    }

def test_create_restaurant_workflow(sample_restaurant_data):
    response = client.post(f"/workflows/restaurant-setup/{sample_restaurant_data['name']}")
    assert response.status_code == 200
    assert "workflow_id" in response.json()

def test_check_workflow_status():
    workflow_id = "some_workflow_id"  # Replace with a valid workflow ID
    response = client.get(f"/workflows/{workflow_id}/status")
    assert response.status_code == 200
    assert "status" in response.json()

def test_batch_process_menu_items(sample_restaurant_data):
    restaurant_id = 1  # Replace with a valid restaurant ID
    response = client.post(f"/workflows/menu-batch-process/{restaurant_id}")
    assert response.status_code == 200
    assert "task_id" in response.json()

def test_get_tasks_by_priority():
    priority_level = "high"  # Example priority level
    response = client.get(f"/tasks/priority/{priority_level}")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_retry_failed_task():
    task_id = "some_task_id"  # Replace with a valid task ID
    response = client.post(f"/tasks/{task_id}/retry")
    assert response.status_code == 200
    assert "message" in response.json()

def test_task_performance_analytics():
    response = client.get("/analytics/task-performance")
    assert response.status_code == 200
    assert isinstance(response.json(), dict)

def test_menu_analytics_processing():
    restaurant_id = 1  # Replace with a valid restaurant ID
    date_range = {"start": "2023-01-01", "end": "2023-01-31"}
    task = celery_app.send_task("analyze_menu_performance", args=[restaurant_id, date_range])
    result = AsyncResult(task.id)
    assert result.status == "PENDING"  # Check if the task is pending

def test_bulk_menu_update():
    restaurant_id = 1  # Replace with a valid restaurant ID
    updates = [
        {"item": "Pizza", "price": 11.99},
        {"item": "Pasta", "price": 9.99}
    ]
    task = celery_app.send_task("bulk_menu_update", args=[restaurant_id, updates])
    result = AsyncResult(task.id)
    assert result.status == "PENDING"  # Check if the task is pending

def test_process_menu_images():
    menu_item_id = 1  # Replace with a valid menu item ID
    image_urls = ["http://example.com/image1.jpg", "http://example.com/image2.jpg"]
    task = celery_app.send_task("process_menu_images", args=[menu_item_id, image_urls])
    result = AsyncResult(task.id)
    assert result.status == "PENDING"  # Check if the task is pending