#!/bin/bash
# setup.sh - Run on EC2 instance

# Update system
sudo apt update && sudo apt upgrade -y

# Install Python and dependencies
sudo apt install python3.11 python3.11-venv python3-pip git -y

# Clone your application (replace with your repo)
cd /home/ubuntu
git clone https://github.com/yourusername/zomato-app.git
cd zomato-app

# Create virtual environment
python3.11 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Option 1: Use AWS ElastiCache Redis (Paid but recommended for production)
# Create ElastiCache Redis cluster through AWS Console
# - Node type: cache.t3.micro
# - 1 replica node
# Note: No free tier for ElastiCache, but very affordable

# Option 2: Install Redis locally on EC2 (Free but less reliable)
sudo apt install redis-server -y
sudo systemctl start redis-server
sudo systemctl enable redis-server

# Configure Redis for production use
sudo nano /etc/redis/redis.conf
# Change: bind 127.0.0.1 to bind 0.0.0.0 (only if using local Redis)
# Set password: requirepass your_secure_password
sudo systemctl restart redis-server

# Create .env file
cat << 'EOF' > .env
DATABASE_URL=sqlite:///./zomato.db
REDIS_URL=redis://localhost:6379/0
# Or if using ElastiCache:
# REDIS_URL=redis://your-elasticache-endpoint:6379/0

CELERY_BROKER_URL=redis://localhost:6379/0
CELERY_RESULT_BACKEND=redis://localhost:6379/0

DEBUG=False
LOG_LEVEL=INFO
EOF

# Your application will be available at:
# FastAPI: http://your-ec2-public-ip:8000
# API Docs: http://your-ec2-public-ip:8000/docs
# Flower Monitor: http://your-ec2-public-ip:5555

# Test the deployment
curl http://your-ec2-public-ip:8000/