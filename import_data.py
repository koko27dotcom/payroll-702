"""
Data Importer for ST702 Payroll
Import existing employees from Excel/CSV
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.models import init_db, get_session, Employee, Company
from core.payroll_engine import MyanmarPayrollCalculator

def import_sample_employees():
    """Import the 64 employees from your Excel"""
    engine = init_db()
    session = get_session(engine)

    # Ensure company exists
    if not session.query(Company).first():
        company = Company(name="Retail Supermarket Chain", code="ST702")
        session.add(company)
        session.commit()

    calc = MyanmarPayrollCalculator()

    # Sample data based on your Excel (first 10 shown, you can add all 64)
    employees_data = [
        # Format: (ID, Name, Department, Status)
        ("BS 0892", "Ei Thuzar Phyu", "Check Out - Cashier", "Active"),
        ("BS 0963", "Win Pa Pa Yoon", "Check Out - Cashier", "Active"),
        ("BS 1027", "Wint War Phue", "Check Out - Cashier", "Active"),
        ("BS 1028", "Saung Hay Ko", "Check Out - Cashier", "Resigned"),
        ("BS 1029", "Thiri Aung", "Check Out - Cashier", "Active"),
        ("BS 1030", "Htet Naing Oo", "Check Out - Cashier", "Active"),
        ("BS 1031", "Khine Thiri San", "Check Out - Cashier", "Resigned"),
        ("BS 1033", "Thon Da Re Myat Noe", "Check Out - Cashier", "Active"),
        ("BS 1046", "Hnin Yadanar Thein Lwin", "Check Out - Cashier", "Active"),
        ("BS 0959", "Theint Zin Phyo", "Check Out - Checker", "Active"),
        ("BS 0999", "Khine Thangyan", "Check Out - Checker", "Active"),
        ("BS 1023", "Phoo Pwint Zin", "Check Out - Checker", "Active"),
        ("BS 1024", "Tin Tin Htwe", "Check Out - Checker", "Active"),
        ("BS 0995", "Htet Thiri Maung", "Check Out - Day Pass", "Resigned"),
        ("BS 0998", "Eaindray Khin", "Check Out - Day Pass", "Active"),
        ("BS 1050", "Hsu Hlaing Myint", "Check Out - Day Pass", "Active"),
        ("BS 1001", "Kyaw Htet", "Customer Sales & Service", "Active"),
        ("BS 1014", "Thiha Kyaw", "Customer Service Hotline", "Active"),
        ("BS 1042", "Arkar Myat Phyo", "Customer Service Hotline", "Active"),
        ("BS 0814", "Ain Gyin Tun", "Data Cleaning", "Active"),
        ("BS 0845", "Aung Kyaw Kyaw", "Dry Food - 1", "Resigned"),
        ("BS 0935", "Zin Win Khaing", "Dry Food - 1", "Active"),
        ("BS 0949", "Aung Khant Thu", "Dry Food - 1", "Active"),
        ("BS 0960", "Ye Nanda", "Dry Food - 1", "Active"),
        ("BS 1041", "Zwel Myat Min", "Dry Food - 1", "Resigned"),
        ("BS 1048", "Khaing Win Htet", "Dry Food - 1", "Active"),
        ("BS 1062", "Moe Kyaw Latt", "Dry Food - 1", "Active"),
        ("BS 1063", "Paing Zay Aung", "Dry Food - 1", "Active"),
        ("BS 0823", "Htet Ye Yint Aung", "Dry Food - 2", "Active"),
        ("BS 0915", "Pyae Pyae Nyein", "Dry Food - 2", "Active"),
        ("BS 0918", "Phyo Paing Lynn", "Dry Food - 2", "Active"),
        ("BS 1006", "Nay Myo Aung", "Dry Food - 2", "Active"),
        ("BS 1037", "Thant Sin Phyo Thu", "Dry Food - 2", "Active"),
        ("BS 0926", "Khant Kyi Naung", "Fresh Food - Bakery", "Active"),
        ("BS 0957", "Htoo Aung Win", "Fresh Food - Bakery", "Active"),
        ("BS 1038", "Soe Htet Kyaw", "Fresh Food - Bakery", "Resigned"),
        ("BS 0812", "Thar Sitt Naing", "Fresh Food - Butchery", "Resigned"),
        ("BS 0850", "Than Zaw", "Fresh Food - Butchery", "Active"),
        ("BS 0951", "Thi Ha Zaw", "Fresh Food - Butchery", "Active"),
        ("BS 0969", "Bo Bo Aung", "Fresh Food - Butchery", "Resigned"),
        ("BS 0970", "T Kyi Lin", "Fresh Food - Butchery", "Active"),
        ("BS 1026", "Aung Si Thu", "Fresh Food - Butchery", "Active"),
        ("BS 1044", "Paw Tun Aung", "Fresh Food - Butchery", "Resigned"),
        ("BS 1058", "Wai Yan Lin", "Fresh Food - Butchery", "Resigned"),
        ("BS 1068", "Myat Min Ko Ko", "Fresh Food - Butchery", "Active"),
        ("BS 1003", "Chit Po Po", "Fresh Food - Dairy & Chill", "Active"),
        ("BS 0791", "Thein Aung", "Fresh Food - Fish", "Active"),
        ("BS 1057", "Kyaw Zin Tun", "Fresh Food - Fish", "Resigned"),
        ("BS 0852", "Than Htike Aung", "Fresh Food - Fruit & Vegetable", "Resigned"),
        ("BS 0909", "Ye Thu Hein", "Fresh Food - Fruit & Vegetable", "Active"),
        ("BS 1004", "Aung Khant Paing", "Fresh Food - Fruit & Vegetable", "Resigned"),
        ("BS 1019", "Kan Kaung Thu", "Fresh Food - Fruit & Vegetable", "Active"),
        ("BS 1069", "Wai Phyo Htet Aung", "Fresh Food - Fruit & Vegetable", "Active"),
        ("BS 1070", "May Thu Zin", "Fresh Food - Fruit & Vegetable", "Active"),
        ("BS 0880", "Hein Zaw Aung", "Goods Receiving", "Resigned"),
        ("BS 0917", "Hnin Ei Phyu", "Goods Receiving", "Active"),
        ("BS 1052", "Zin Phyo", "Goods Receiving", "Active"),
        ("BS 1067", "Theint Thida", "In-Store Quality Assurance Agent", "Active"),
        ("BS 1008", "Saw Than Shwe", "Non Food - 1", "Active"),
        ("BS 1034", "Zayar Lin", "Non Food - 1", "Active"),
        ("BS 1066", "Htet Arkar Lin", "Non Food - 2", "Active"),
        ("BS 0513", "Pyae Sone Phyo", "Sales Representative", "Active"),
        ("BS 0997", "Khant Min Nyo", "Sales Representative", "Resigned"),
        ("BS 1009", "Khaing Khaing San", "Sales Representative", "Active"),
    ]

    count = 0
    for emp_id, name, dept, status in employees_data:
        # Check if exists
        existing = session.query(Employee).filter_by(employee_id=emp_id).first()
        if existing:
            continue

        # Split name (simple logic - first word is first name, rest is last)
        name_parts = name.split()
        first_name = name_parts[0]
        last_name = ' '.join(name_parts[1:]) if len(name_parts) > 1 else ''

        emp = Employee(
            company_id=1,
            employee_id=emp_id,
            first_name=first_name,
            last_name=last_name,
            full_name=name,
            department=dept,
            status=status,
            base_salary_tier='active' if status == 'Active' else 'resigned',
            hire_date=datetime(2020, 1, 1).date()  # Default
        )
        session.add(emp)
        count += 1

    session.commit()
    print(f"✓ Imported {count} employees")
    print(f"✓ Active employees: {session.query(Employee).filter_by(status='Active').count()}")
    print(f"✓ Resigned employees: {session.query(Employee).filter_by(status='Resigned').count()}")

    return count

def verify_calculations():
    """Verify calculations match Excel"""
    print("\n" + "="*60)
    print("VERIFYING CALCULATIONS AGAINST EXCEL")
    print("="*60)

    calc = MyanmarPayrollCalculator()

    test_cases = [
        {
            'name': 'Active Cashier (BS 0892)',
            'emp': {'employee_id': 'BS 0892', 'full_name': 'Ei Thuzar Phyu', 
                   'department': 'Check Out - Cashier', 'status': 'Active'},
            'expected': {'gross': 345000, 'ssb': 5000, 'net': 340000, 
                        'service': 61200, 'grand': 401200}
        },
        {
            'name': 'Resigned Cashier (BS 1028)',
            'emp': {'employee_id': 'BS 1028', 'full_name': 'Saung Hay Ko', 
                   'department': 'Check Out - Cashier', 'status': 'Resigned'},
            'expected': {'gross': 306000, 'ssb': 4220, 'net': 301780, 
                        'service': 54320.4, 'grand': 356100.4}
        },
        {
            'name': 'Active Butchery (BS 0850)',
            'emp': {'employee_id': 'BS 0850', 'full_name': 'Than Zaw', 
                   'department': 'Fresh Food - Butchery', 'status': 'Active'},
            'expected': {'gross': 360000, 'ssb': 5000, 'net': 355000, 
                        'service': 63900, 'grand': 418900}
        }
    ]

    period = {'year': 2026, 'month': 2}
    attendance = {'working_days': 30, 'days_present': 30, 'unpaid_leave_days': 0}

    all_passed = True
    for test in test_cases:
        result = calc.calculate_payroll(test['emp'], attendance, period)
        exp = test['expected']

        print(f"\n{test['name']}:")
        print(f"  Gross: Expected {exp['gross']:,.0f} | Got {result['earnings']['gross_salary']:,.0f} {'✓' if abs(result['earnings']['gross_salary'] - exp['gross']) < 1 else '✗'}")
        print(f"  SSB:   Expected {exp['ssb']:,.0f} | Got {result['deductions']['ssb_employee']:,.0f} {'✓' if abs(result['deductions']['ssb_employee'] - exp['ssb']) < 1 else '✗'}")
        print(f"  Net:   Expected {exp['net']:,.0f} | Got {result['net_salary']:,.0f} {'✓' if abs(result['net_salary'] - exp['net']) < 1 else '✗'}")
        print(f"  Grand: Expected {exp['grand']:,.0f} | Got {result['grand_total']:,.0f} {'✓' if abs(result['grand_total'] - exp['grand']) < 1 else '✗'}")

        if any([
            abs(result['earnings']['gross_salary'] - exp['gross']) >= 1,
            abs(result['deductions']['ssb_employee'] - exp['ssb']) >= 1,
            abs(result['net_salary'] - exp['net']) >= 1,
            abs(result['grand_total'] - exp['grand']) >= 1
        ]):
            all_passed = False

    print("\n" + "="*60)
    if all_passed:
        print("✓ ALL CALCULATIONS VALIDATED SUCCESSFULLY")
    else:
        print("✗ SOME CALCULATIONS NEED REVIEW")
    print("="*60)

    return all_passed

if __name__ == "__main__":
    from datetime import datetime

    print("Myanmar Retail Payroll - Data Import & Verification")
    print("="*60)

    # Import employees
    count = import_sample_employees()

    # Verify calculations
    verify_calculations()
