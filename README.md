# Employee Payroll Management System (Python & MySQL)

A modular, menu-driven **Employee Payroll Management System** built using **Python** and **MySQL**. The application automates employee lifecycle management, daily attendance tracking, monthly bonuses and extra deductions, automated salary calculations, appraisal revision logging, and executive SQL reporting.

---

## Key Features

1. **Admin Authentication (`admin.py`)**
   - Credential verification against MySQL and password update support.
2. **Employee Management (`employee.py`)**
   - Full CRUD operations (`Add`, `View`, `Search`, `Update`, `Delete`) with `INNER JOIN` department mapping and automatic soft-deactivation (`status = 'INACTIVE'`) when historical payroll or attendance records exist.
3. **Attendance Management (`attendance.py`)**
   - Daily attendance logging (`Present`, `Half Day`, `Absent`, `Paid Leave`, `Unpaid Leave`), composite `UNIQUE(employee_id, attendance_date)` duplicate protection, and monthly day aggregation.
4. **Bonuses & Extra Deductions (`bonus.py`, `deduction.py`)**
   - Tracks monthly allowances/bonuses and extra deductions per employee with `COALESCE(SUM(...), 0)` aggregation.
5. **Automated Payroll Processing (`payroll.py`)**
   - Dynamically computes **HRA (20%)**, **DA (10%)**, **PF (12%)**, **Tax (5%)**, **Leave Deductions**, **Gross Salary**, and **Net Salary**.
   - Prevents duplicate monthly payroll runs via `UNIQUE(employee_id, payroll_month, payroll_year)` and supports payment status updates (`PAID` with `CURDATE()`).
6. **Salary Revision & Appraisal Tracking (`salary_history.py`)**
   - Atomically logs old vs. new salaries in `salary_history` and updates `employees.basic_salary` inside a single database transaction (`commit` / `rollback`).
7. **Executive SQL Analytics (`reports.py`)**
   - Generates **Department-Wise Salary Summaries** (`GROUP BY`, `COUNT`, `SUM`, `AVG`), **Monthly Company Payroll Summaries**, and **Monthly Employee Attendance Summaries**.

---

## Project Structure

```text
EmployeePayrollSystem/
├── main.py               # Interactive CLI menu and entry point
├── database.py           # MySQL connection helper using environment variables
├── admin.py              # Admin login and password management
├── employee.py           # Employee CRUD and soft-deactivation logic
├── attendance.py         # Daily attendance and monthly day calculations
├── bonus.py              # Monthly employee bonus management
├── deduction.py          # Monthly extra deduction management
├── payroll.py            # Salary calculation engine and payslip generation
├── salary_history.py     # Atomic salary revision logging
├── reports.py            # Analytical SQL reports (Department, Payroll, Attendance)
├── schema.sql            # Complete MySQL DDL schema and starter seed data
├── requirements.txt      # Python dependencies
└── .gitignore            # Excludes .env and __pycache__
```

---

## Setup & Installation

1. **Clone the Repository**
   ```bash
   git clone https://github.com/Anuradha7259/Employee-Payroll-Management-System.git
   cd Employee-Payroll-Management-System
   ```

2. **Install Python Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Initialize the MySQL Database**
   - Open MySQL Workbench (or MySQL CLI) and run the full `schema.sql` script to create the `employee_payroll` database, all 8 normalized tables, and starter lookup data.

4. **Configure Environment Variables**
   - Create a `.env` file in the root folder and add your local MySQL password:
     ```env
     DB_PASSWORD=your_mysql_password
     ```

5. **Run the Application**
   ```bash
   python main.py
   ```
   - Default login credentials: `admin` / `admin123`
