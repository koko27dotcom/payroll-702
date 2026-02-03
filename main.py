#!/usr/bin/env python3
"""
Myanmar Retail Payroll System
ST702 - Customized for your business
"""
import sys
import os

def check_setup():
    """Check if system is ready"""
    try:
        import sqlalchemy
        import yaml
        print("✓ Dependencies OK (SQLAlchemy, PyYAML)")
        return True
    except ImportError as e:
        print(f"✗ Missing: {e}")
        print("Run: pip install -r requirements.txt")
        return False

def main():
    print("="*70)
    print("  MYANMAR RETAIL PAYROLL SYSTEM")
    print("  ST702 - Customized for Your Business")
    print("="*70)

    if not check_setup():
        return

    # Check if database has employees
    from core.models import init_db, get_session, Employee
    engine = init_db()
    session = get_session(engine)

    emp_count = session.query(Employee).count()

    print(f"\n📊 Database Status:")
    print(f"   Employees: {emp_count}")

    if emp_count == 0:
        print("\n⚠️  No employees found!")
        print("   Run: python import_data.py")
        print("   This will import your 64 employees from the Excel")
        return

    print(f"\n🚀 Starting Payroll System...")
    print("-"*70)

    from gui.main_app import main as gui_main
    gui_main()

if __name__ == "__main__":
    main()
