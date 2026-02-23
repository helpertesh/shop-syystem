#!/bin/bash
# Setup script for Shop Management System

echo "Setting up Shop Management System..."

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Run migrations
echo "Running migrations..."
python manage.py makemigrations
python manage.py migrate

# Create initial shops
echo "Creating initial shops..."
python manage.py shell < create_initial_shops.py

echo "Setup complete!"
echo "To start the server, run: python manage.py runserver"
echo "To create a superuser, run: python manage.py createsuperuser"

