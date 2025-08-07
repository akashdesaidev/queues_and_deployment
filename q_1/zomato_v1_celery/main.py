import os
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from celery import Celery
from pydantic import BaseModel
from typing import Dict, Any, Optional
from datetime import datetime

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

# Task status tracking model
class TaskStatus(BaseModel):
    task_id: str
    status: str  # PENDING, PROCESSING, SUCCESS, FAILURE
    progress: Optional[int] = 0
    result: Optional[Dict[str, Any]] = None
    error: Optional[str] = None
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None

# Background task for generating restaurant report
@celery_app.task(bind=True, name="generate_restaurant_report")
def generate_restaurant_report(self, cuisine_type: str):
    # Simulate report generation
    for progress in range(0, 101, 25):
        self.update_state(state='PROGRESS', meta={'progress': progress})
    return {"total_restaurants": 100, "average_rating": 4.5, "popular_cuisines": [cuisine_type]}

# Background task for synchronizing restaurant data
@celery_app.task(name="sync_restaurant_data")
def sync_restaurant_data(restaurant_id: int):
    # Simulate data synchronization
    return {"status": "Data synchronized for restaurant ID: {}".format(restaurant_id)}

# Background task for sending notifications
@celery_app.task(name="send_restaurant_notifications")
def send_restaurant_notifications(restaurant_data: dict, notification_type: str):
    # Simulate sending notifications
    return {"status": "Notifications sent for restaurant", "data": restaurant_data}

# API endpoint to start report generation
@app.post("/tasks/generate-report/{cuisine_type}")
async def start_report_generation(cuisine_type: str):
    task = generate_restaurant_report.apply_async(args=[cuisine_type])
    return JSONResponse({"task_id": task.id})

# API endpoint to check task status
@app.get("/tasks/status/{task_id}")
async def get_task_status(task_id: str):
    task = generate_restaurant_report.AsyncResult(task_id)
    if task.state == 'PENDING':
        response = {
            'task_id': task.id,
            'status': task.state,
            'progress': 0
        }
    elif task.state != 'FAILURE':
        response = {
            'task_id': task.id,
            'status': task.state,
            'progress': task.info.get('progress', 100),
            'result': task.result
        }
    else:
        response = {
            'task_id': task.id,
            'status': task.state,
            'error': str(task.info)  # this is the exception raised
        }
    return JSONResponse(response)

# API endpoint to list all active tasks
@app.get("/tasks/list")
async def list_active_tasks():
    # This is a placeholder for listing active tasks
    return JSONResponse({"message": "List of active tasks is not implemented yet."})

# API endpoint to cancel a running task
@app.delete("/tasks/cancel/{task_id}")
async def cancel_task(task_id: str):
    task = generate_restaurant_report.AsyncResult(task_id)
    if task.state in ['PENDING', 'PROGRESS']:
        task.revoke(terminate=True)
        return JSONResponse({"message": "Task cancelled."})
    else:
        raise HTTPException(status_code=400, detail="Task cannot be cancelled.")

# API endpoint to trigger data synchronization
@app.post("/restaurants/{restaurant_id}/sync")
async def trigger_data_sync(restaurant_id: int):
    task = sync_restaurant_data.apply_async(args=[restaurant_id])
    return JSONResponse({"task_id": task.id})

# API endpoint to check Celery worker status
@app.get("/workers/status")
async def check_worker_status():
    # This is a placeholder for checking worker status
    return JSONResponse({"message": "Worker status check is not implemented yet."})