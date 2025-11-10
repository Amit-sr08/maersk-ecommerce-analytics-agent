#!/bin/bash

# Run script for the E-commerce Analytics Agent

echo "🛒 Starting Maersk E-Commerce Analytics Agent..."

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "⚠️  Warning: .env file not found!"
    echo "Please create a .env file with your GEMINI_API_KEY"
    echo "You can copy .env.example as a template"
    exit 1
fi

# Run the application
echo "Starting Streamlit app..."
streamlit run app.py

