from datetime import datetime
from typing import Optional, Dict, Any
from pydantic import BaseModel

class Restaurant(BaseModel):
    id: int
    name: str
    cuisine_type: str
    location: str
    rating: float
    created_at: datetime = datetime.now()
    updated_at: datetime = datetime.now()

class TaskStatus(BaseModel):
    task_id: str
    status: str  # PENDING, PROCESSING, SUCCESS, FAILURE
    progress: Optional[int] = 0
    result: Optional[Dict[str, Any]] = None
    error: Optional[str] = None
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None

class RestaurantReport(BaseModel):
    total_restaurants: int
    average_rating: float
    popular_cuisines: Dict[str, int]  # cuisine name and count

class Notification(BaseModel):
    restaurant_id: int
    notification_type: str
    message: str
    sent_at: datetime = datetime.now()