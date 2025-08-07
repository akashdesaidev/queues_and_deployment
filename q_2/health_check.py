from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
import requests

app = FastAPI()

@app.get("/health")
async def health_check():
    """
    Health check endpoint to verify the status of the application.
    Returns a JSON response indicating the health status.
    """
    try:
        # Check if the application is running
        response = requests.get("http://localhost:8000")  # Adjust the URL as needed
        if response.status_code == 200:
            return JSONResponse(content={"status": "healthy"}, status_code=200)
        else:
            return JSONResponse(content={"status": "unhealthy"}, status_code=500)
    except requests.exceptions.RequestException as e:
        # Handle any exceptions that occur during the request
        return JSONResponse(content={"status": "unhealthy", "error": str(e)}, status_code=500)

@app.get("/health/database")
async def database_health_check():
    """
    Health check endpoint for the database connection.
    Returns a JSON response indicating the database health status.
    """
    try:
        # Simulate a database connection check
        # Replace with actual database connection logic
        db_response = True  # Simulate successful database connection
        if db_response:
            return JSONResponse(content={"database_status": "healthy"}, status_code=200)
        else:
            return JSONResponse(content={"database_status": "unhealthy"}, status_code=500)
    except Exception as e:
        return JSONResponse(content={"database_status": "unhealthy", "error": str(e)}, status_code=500)

@app.get("/health/celery")
async def celery_health_check():
    """
    Health check endpoint for the Celery worker status.
    Returns a JSON response indicating the Celery health status.
    """
    try:
        # Simulate a Celery worker status check
        # Replace with actual Celery status check logic
        celery_response = True  # Simulate successful Celery worker status
        if celery_response:
            return JSONResponse(content={"celery_status": "healthy"}, status_code=200)
        else:
            return JSONResponse(content={"celery_status": "unhealthy"}, status_code=500)
    except Exception as e:
        return JSONResponse(content={"celery_status": "unhealthy", "error": str(e)}, status_code=500)