@echo off
echo ==========================================
echo  MYANMAR RETAIL PAYROLL - SETUP
echo  ST702 Deployment
echo ==========================================
echo.

:: Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found! Please install Python 3.8 or higher.
    pause
    exit /b 1
)

echo [1/4] Python found...

:: Install requirements
echo [2/4] Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo [ERROR] Failed to install dependencies.
    pause
    exit /b 1
)

echo [3/4] Setting up database...
python -c "from core.models import init_db; init_db()"

echo [4/4] Importing employees...
python import_data.py

echo.
echo ==========================================
echo  SETUP COMPLETE!
echo ==========================================
echo.
echo To start the payroll system:
echo   python main.py
echo.
pause
