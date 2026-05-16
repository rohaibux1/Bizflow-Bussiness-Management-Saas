#!/bin/bash
echo "============================================"
echo "  BizFlow - Mac/Linux Setup"
echo "============================================"
echo ""

echo "[1/4] Creating virtual environment..."
python3 -m venv venv
source venv/bin/activate

echo "[2/4] Installing Django..."
pip install -r requirements.txt

echo "[3/4] Running migrations..."
python manage.py makemigrations
python manage.py migrate

echo "[4/4] Creating superuser..."
echo "Please enter your admin credentials:"
python manage.py createsuperuser

echo ""
echo "============================================"
echo "  Setup complete!"
echo "  Run: python manage.py runserver"
echo "  Open: http://127.0.0.1:8000"
echo "============================================"
