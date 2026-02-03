# 🇲🇲 Myanmar Retail Payroll System

**Custom-built for ST702** - A complete payroll solution for Myanmar-based retail/wholesale businesses.

## 📋 What Makes This Special

This system is **deeply customized** based on your actual payroll data (ST702_Payroll_2026-02-01.xlsx):

### ✅ Exact Payroll Structure
- **Base Salary Tiers**: Active (234,000 MMK) vs Resigned (195,000 MMK)
- **5 Allowance Types**: Meal, Transport, COLA, Position, Attendance
- **Department-Based Variations**: 18 different departments with specific allowance rules
- **SSB Calculation**: 2% employee (capped at 5,000 MMK) + 3% employer
- **Service Charge**: 18% of Net Salary (unique employer payment)

### 🏢 Your 18 Departments
```
Check Out - Cashier (Position: 10k, Attendance: 40k)
Check Out - Checker (Position: 0, Attendance: 25k)
Check Out - Day Pass (Position: 0, Attendance: 25k)
Fresh Food - Butchery (Position: 25k, Attendance: 40k)
... (15 more departments)
```

## 🚀 Quick Start

### 1. Install
```bash
pip install -r requirements.txt
```

### 2. Import Your Employees
```bash
python import_data.py
```
This imports all 64 employees from your Excel file.

### 3. Run the System
```bash
python main.py
```

## 💻 Features

### For HR Staff
- **Employee Management**: Add/edit 64+ employees across 18 departments
- **Attendance Tracking**: Handle unpaid leave, absences
- **One-Click Payroll**: Process all employees for the month
- **Payslip Generation**: Professional payslips with exact calculations
- **Monthly Summary**: Total breakdown matching your Excel format

### For Management
- **Cost Analysis**: See total employer costs (Salary + SSB + Service Charge)
- **Department Reports**: Breakdown by department
- **Excel Export**: Generate files matching your current format

## 📊 Calculation Logic

### Example: Active Cashier (Ei Thuzar Phyu)
```
Basic Salary:           234,000
Meal Allowance:          25,000
Transport Allowance:     20,000
COLA:                    16,000
Position Allowance:      10,000  (Cashier gets 10k)
Attendance Allowance:    40,000  (Cashier gets 40k)
─────────────────────────────────
GROSS SALARY:           345,000

SSB Employee (2%):        5,000  (capped)
─────────────────────────────────
NET SALARY:             340,000

Service Charge (18%):    61,200
═════════════════════════════════
GRAND TOTAL PAYABLE:    401,200
```

### Example: Resigned Employee
Same calculation but Base Salary = 195,000 MMK

## 🗂️ Project Structure

```
myanmar_retail_payroll/
├── config/
│   └── company_config.yaml     # Your specific payroll rules
├── core/
│   ├── models.py               # Database (SQLite)
│   └── payroll_engine.py       # Exact calculation logic
├── gui/
│   └── main_app.py             # Desktop application
├── database/
│   └── payroll.db              # Local data storage
├── import_data.py              # Import your 64 employees
├── main.py                     # Start here
└── requirements.txt
```

## 🔧 Customization

### Changing Allowances
Edit `config/company_config.yaml`:
```yaml
standard_allowances:
  meal: 30000        # Change from 25k to 30k
  transport: 25000   # Change from 20k to 25k
```

### Adding New Department
Add to the `departments` list and set `position_allowances`.

### Modifying SSB Rates
Update `deductions` section (currently 2% / 3%).

## 📈 Reports Available

1. **Monthly Payroll Summary**
   - Total Gross, Net, Deductions
   - SSB Payable (Employee + Employer)
   - Total Service Charges
   - Grand Total Payable

2. **Individual Payslips**
   - Complete breakdown
   - Employer cost details
   - Printable format

3. **Department Analysis**
   - Costs by department
   - Headcount by department

## 🛡️ Data Security

- **100% Local**: SQLite database on your computer
- **No Cloud**: No internet connection required
- **Backup**: Simply copy `database/payroll.db`

## 📝 Notes

- Currency: MMK (Myanmar Kyat)
- Working Days: 30 days (configurable)
- Payroll Frequency: Monthly
- SSB Cap: 5,000 MMK for employees

## 🆘 Support

If calculations don't match your Excel:
1. Check `import_data.py` - it validates against 3 test cases
2. Review `config/company_config.yaml` for rates
3. Verify employee status (Active vs Resigned)

---

**Built specifically for your ST702 payroll structure.**
