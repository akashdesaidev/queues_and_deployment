from fastapi import APIRouter, HTTPException, BackgroundTasks
from celery.result import AsyncResult
from .tasks import generate_restaurant_report, sync_restaurant_data, send_restaurant_notifications
from .schemas import TaskStatus
from typing import List

router = APIRouter()

@router.post("/tasks/generate-report/{cuisine_type}")
async def start_report_generation(cuisine_type: str, background_tasks: BackgroundTasks):
    task = generate_restaurant_report.delay(cuisine_type)
    background_tasks.add_task(track_task_status, task.id)
    return {"task_id": task.id}

@router.get("/tasks/status/{task_id}", response_model=TaskStatus)
async def get_task_status(task_id: str):
    task_result = AsyncResult(task_id)
    if task_result.state == 'PENDING':
        return TaskStatus(task_id=task_id, status='PENDING', progress=0)
    elif task_result.state != 'FAILURE':
        return TaskStatus(task_id=task_id, status=task_result.state, result=task_result.result)
    else:
        return TaskStatus(task_id=task_id, status='FAILURE', error=str(task_result.info))

@router.get("/tasks/list")
async def list_active_tasks():
    # This is a placeholder for listing active tasks
    return {"message": "List of active tasks is not implemented yet."}

@router.delete("/tasks/cancel/{task_id}")
async def cancel_task(task_id: str):
    task_result = AsyncResult(task_id)
    if task_result.state in ['PENDING', 'STARTED']:
        task_result.revoke(terminate=True)
        return {"message": f"Task {task_id} has been cancelled."}
    else:
        raise HTTPException(status_code=404, detail="Task not found or already completed.")

@router.post("/restaurants/{restaurant_id}/sync")
async def sync_restaurant(restaurant_id: int):
    task = sync_restaurant_data.delay(restaurant_id)
    return {"task_id": task.id}

@router.get("/workers/status")
async def check_worker_status():
    # This is a placeholder for checking worker status
    return {"message": "Worker status check is not implemented yet."}

async def track_task_status(task_id: str):
    # This function can be used to track task status in the background
    pass