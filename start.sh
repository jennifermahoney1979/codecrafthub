#!/bin/bash
# Start the Courses API server

echo "Installing dependencies..."
pip install -r requirements.txt

echo "Starting Flask application..."
python app.py
