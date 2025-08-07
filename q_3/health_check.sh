#!/bin/bash
# health_check.sh - Script to check the health of the food delivery system

# Function to check if a service is active
check_service() {
    local service_name=$1
    if systemctl is-active --quiet "$service_name"; then
        echo "$service_name is running."
    else
        echo "$service_name is not running!"
        exit 1
    fi
}

# Function to check database connectivity
check_database() {
    if sqlite3 ./zomato.db "SELECT 1;" > /dev/null 2>&1; then
        echo "Database is reachable."
    else
        echo "Database is not reachable!"
        exit 1
    fi
}

# Function to check Redis connectivity
check_redis() {
    if redis-cli ping | grep -q PONG; then
        echo "Redis is reachable."
    else
        echo "Redis is not reachable!"
        exit 1
    fi
}

# Function to check external service health (example: payment gateway)
check_external_service() {
    local url="https://api.paymentgateway.com/health"
    if curl -s --head "$url" | grep "200 OK" > /dev/null; then
        echo "External service is reachable."
    else
        echo "External service is not reachable!"
        exit 1
    fi
}

# Main health check
echo "Starting health check..."

check_service zomato-api
check_service zomato-worker
check_service flower

check_database
check_redis
check_external_service

echo "All services are healthy!"