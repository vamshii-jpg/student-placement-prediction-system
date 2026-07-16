@echo off
echo ========================================
echo Student Placement Prediction System
echo Quick Start Script
echo ========================================
echo.

echo Step 1: Installing dependencies...
pip install django pandas numpy scikit-learn xlwt
echo.

echo Step 2: Creating database migrations...
python manage.py makemigrations Remote_User
python manage.py makemigrations Service_Provider
echo.

echo Step 3: Applying migrations...
python manage.py migrate
echo.

echo Step 4: Testing prediction system...
python test_prediction.py
echo.

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo To start the server, run:
echo     python manage.py runserver
echo.
echo Then open your browser to:
echo     Student Portal: http://localhost:8000/
echo     Admin Portal: http://localhost:8000/serviceproviderlogin/
echo.
echo Admin Credentials:
echo     Username: Admin
echo     Password: Admin
echo.
pause
