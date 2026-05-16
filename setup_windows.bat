@echo off
echo ============================================
echo   BizFlow - Windows Setup
echo ============================================
echo.

echo [1/4] Creating virtual environment...
python -m venv venv
call venv\Scripts\activate

echo [2/4] Installing Django...
pip install -r requirements.txt

echo [3/4] Running migrations...
python manage.py makemigrations
python manage.py migrate

echo [4/4] Creating superuser...
echo Please enter your admin credentials:
python manage.py createsuperuser

echo.
echo ============================================
echo   Setup complete!
echo   Run: python manage.py runserver
echo   Open: http://127.0.0.1:8000
echo ============================================
pause
