import os
import sys
import logging
from celery import Celery
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize Celery application
def make_celery(app):
    celery = Celery(
        app.import_name,
        backend=os.getenv('CELERY_RESULT_BACKEND'),
        broker=os.getenv('CELERY_BROKER_URL')
    )
    celery.conf.update(app.config)
    return celery

# Create a Celery instance
app = make_celery(sys.modules[__name__])

# Import tasks to ensure they are registered
import tasks

if __name__ == '__main__':
    # Start the Celery worker
    logger.info("Starting Celery worker...")
    app.start()