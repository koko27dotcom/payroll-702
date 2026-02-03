#!/bin/bash
echo "=========================================="
echo " MYANMAR RETAIL PAYROLL - SETUP"
echo " ST702 Deployment"
echo "=========================================="
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python3 not found! Please install Python 3.8 or higher."
    exit 1
fi

echo "[1/4] Python found..."

echo "[2/4] Installing dependencies..."
pip3 install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "[ERROR] Failed to install dependencies."
    exit 1
fi

echo "[3/4] Setting up database..."
python3 -c "from core.models import init_db; init_db()"

echo "[4/4] Importing employees..."
python3 import_data.py

echo ""
echo "=========================================="
echo " SETUP COMPLETE!"
echo "=========================================="
echo ""
echo "To start the payroll system:"
echo "  python3 main.py"
echo ""
read -p "Press Enter to continue..."
