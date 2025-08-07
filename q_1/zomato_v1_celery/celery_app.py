import os
from celery import Celery
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Initialize Celery application
celery_app = Celery(
    'zomato_v1_celery',
    broker=os.getenv('REDIS_URL'),  # Redis URL for broker
    backend=os.getenv('REDIS_URL')   # Redis URL for result backend
)

# Optional: Configure Celery settings
celery_app.conf.update(
    task_routes={
        'tasks.generate_restaurant_report': {'queue': 'reporting'},
        'tasks.sync_restaurant_data': {'queue': 'synchronization'},
        'tasks.send_restaurant_notifications': {'queue': 'notifications'},
    },
    task_serializer='json',
    result_serializer='json',
    accept_content=['json'],
    timezone='UTC',
    enable_utc=True,
)

# Optional: Define periodic tasks or other configurations here
@celery_app.on_after_configure.connect
def setup_periodic_tasks(sender, **kwargs):
    # Example: sender.add_periodic_task(10.0, some_task.s(), name='add every 10')
    pass

if __name__ == '__main__':
    celery_app.start()