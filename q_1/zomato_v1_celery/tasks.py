import os
from celery import Celery
from datetime import datetime
from typing import Optional, Dict, Any
from celery.result import AsyncResult
from fastapi import FastAPI, HTTPException

# Load environment variables
from dotenv import load_dotenv
load_dotenv()

# Initialize FastAPI
app = FastAPI()

# Configure Celery
celery_app = Celery(
    'tasks',
    broker=os.getenv('REDIS_URL'),
    backend=os.getenv('REDIS_URL')
)

class TaskStatus:
    def __init__(self, task_id: str, status: str, progress: Optional[int] = 0,
                 result: Optional[Dict[str, Any]] = None, error: Optional[str] = None,
                 started_at: Optional[datetime] = None, completed_at: Optional[datetime] = None):
        self.task_id = task_id
        self.status = status
        self.progress = progress
        self.result = result
        self.error = error
        self.started_at = started_at
        self.completed_at = completed_at

@celery_app.task(bind=True, name="generate_restaurant_report")
def generate_restaurant_report(self, cuisine_type: str):
    # Simulate report generation
    total_restaurants = 100  # Example data
    average_rating = 4.5  # Example data
    popular_cuisines = ["Italian", "Chinese", "Indian"]  # Example data

    for progress in range(0, 101, 25):
        self.update_state(state='PROGRESS', meta={'progress': progress})
        # Simulate time-consuming task
        time.sleep(1)

    return {
        'total_restaurants': total_restaurants,
        'average_rating': average_rating,
        'popular_cuisines': popular_cuisines
    }

@celery_app.task(name="sync_restaurant_data")
def sync_restaurant_data(restaurant_id: int):
    # Simulate data synchronization
    # Update restaurant information from third-party sources
    return {"status": "synchronized", "restaurant_id": restaurant_id}

@celery_app.task(name="send_restaurant_notifications")
def send_restaurant_notifications(restaurant_data: dict, notification_type: str):
    # Simulate sending notifications
    return {"status": "notifications sent", "data": restaurant_data, "type": notification_type}

@app.post("/tasks/generate-report/{cuisine_type}")
async def start_report_generation(cuisine_type: str):
    task = generate_restaurant_report.delay(cuisine_type)
    return {"task_id": task.id}

@app.get("/tasks/status/{task_id}")
async def get_task_status(task_id: str):
    task_result = AsyncResult(task_id, app=celery_app)
    if task_result.state == 'PENDING':
        return TaskStatus(task_id=task_id, status='PENDING')
    elif task_result.state != 'FAILURE':
        return TaskStatus(task_id=task_id, status=task_result.state, progress=task_result.info.get('progress', 0), result=task_result.result)
    else:
        return TaskStatus(task_id=task_id, status='FAILURE', error=str(task_result.info))

@app.get("/tasks/list")
async def list_active_tasks():
    # This would typically return a list of active tasks
    return {"active_tasks": []}

@app.delete("/tasks/cancel/{task_id}")
async def cancel_task(task_id: str):
    task_result = AsyncResult(task_id, app=celery_app)
    if task_result.state in ['PENDING', 'PROGRESS']:
        task_result.revoke(terminate=True)
        return {"status": "task cancelled"}
    else:
        raise HTTPException(status_code=404, detail="Task not found or already completed")

@app.post("/restaurants/{restaurant_id}/sync")
async def trigger_data_sync(restaurant_id: int):
    task = sync_restaurant_data.delay(restaurant_id)
    return {"task_id": task.id}

@app.get("/workers/status")
async def check_worker_status():
    # This would typically return the status of the Celery workers
    return {"worker_status": "running"}