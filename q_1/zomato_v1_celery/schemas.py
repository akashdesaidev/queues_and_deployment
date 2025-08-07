from pydantic import BaseModel
from typing import Optional, Dict, Any
from datetime import datetime

class TaskStatus(BaseModel):
    task_id: str
    status: str  # PENDING, PROCESSING, SUCCESS, FAILURE
    progress: Optional[int] = 0
    result: Optional[Dict[str, Any]] = None
    error: Optional[str] = None
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None

class RestaurantReportRequest(BaseModel):
    cuisine_type: str

class SyncRestaurantDataRequest(BaseModel):
    restaurant_id: int

class NotificationRequest(BaseModel):
    restaurant_data: Dict[str, Any]
    notification_type: str

class TaskListResponse(BaseModel):
    tasks: list[TaskStatus]