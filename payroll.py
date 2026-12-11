from database import get_connection
from mysql.connector import Error
from attendance import AttendanceManager
from bonus import BonusManager
from deduction import DeductionManager
class PayrollManager:
    def __init__(self):
        self.att_manager = AttendanceManager()
        self.bonus_manager = BonusManager()
        self.deduction_manager = DeductionManager()
    def calculate_salary(self, employee_id, month, year, working_days=30):
        con = get_connection()
        if not con:
            return None
        try:
            cur = con.cursor()
            query = """SELECT basic_salary, status FROM employees
            WHERE employee_id = %s"""
            cur.execute(query, (employee_id,))
            emp = cur.fetchone()
            if not emp:
                print("Employee not found")
                return None
            basic_salary = float(emp[0])
            status = emp[1]
            if status != 'ACTIVE':
                print("Cannot process payroll for INACTIVE Employees")
                return None
        except Error as e:
            print("Error fetching employee:", e)
            return None
        finally:
            cur.close()
            con.close()
        present_days = self.att_manager.calculate_present_days(employee_id, month, year)
        absent_days = self.att_manager.calculate_absent_days(employee_id, month, year)
        bonus_amount = self.bonus_manager.get_total_bonus(employee_id, month, year)
        other_deductions = self.deduction_manager.get_total_deduction(employee_id, month, year)
        per_day_salary = round(basic_salary / working_days, 2)
        hra = round(basic_salary * 0.20, 2)
        da = round(basic_salary * 0.10, 2)
        gross_salary = round(basic_salary + hra + da + bonus_amount, 2)
        pf_deduction = round(basic_salary * 0.12, 2)
        tax_deduction = round(gross_salary * 0.05, 2)
        leave_deduction = round(absent_days * per_day_salary, 2)
        total_deductions = round(pf_deduction + tax_deduction + leave_deduction + other_deductions, 2)
        net_salary = round(gross_salary - total_deductions, 2)
        return { "employee_id": employee_id, "month": month, "year": year, "working_days": working_days, "present_days": present_days, "absent_days": absent_days, "basic_salary": basic_salary, "hra": hra, "da": da, "bonus_amount": bonus_amount, "gross_salary": gross_salary, "pf_deduction": pf_deduction, "tax_deduction": tax_deduction, "leave_deduction": leave_deduction, "other_deductions": other_deductions, "total_deductions": total_deductions, "net_salary": net_salary }
    def generate_payroll(self, employee_id, month, year, working_days=30):
        data = self.calculate_salary(employee_id, month, year, working_days)
        if not data:
            return False
        con = get_connection()
        if not con:
            return False
        try:
            cur = con.cursor()
            query = """INSERT INTO payroll (employee_id, payroll_month, payroll_year, basic_salary, working_days, present_days, absent_days, bonus, absent_deduction, other_deductions, gross_salary, net_salary) 
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"""
            cur.execute(query, (data['employee_id'], data['month'], data['year'], data['basic_salary'], data['working_days'], data['present_days'], data['absent_days'], data['bonus_amount'], data['leave_deduction'], round(data['pf_deduction'] + data['tax_deduction'] + data['other_deductions'], 2), data['gross_salary'], data['net_salary']))
            con.commit()
            print("Payroll generated successfully")
            return True
        except Error as e:
            if e.errno == 1062:
                print("Payroll already generated for this employee and month")
            else:
                print("Error generating payroll:", e)
            return False
        finally:
            cur.close()
            con.close()
    def view_payroll(self, employee_id):
        con = get_connection()
        if not con:
            return []
        try:
            cur = con.cursor()
            query = """SELECT p.payroll_id, e.employee_name, p.payroll_month, p.payroll_year, p.gross_salary, (p.absent_deduction + p.other_deductions) AS total_deductions, p.net_salary, p.payment_status FROM payroll p
            INNER JOIN employees e ON p.employee_id = e.employee_id
            WHERE p.employee_id = %s
            ORDER BY p.payroll_year DESC, p.payroll_month DESC"""
            cur.execute(query, (employee_id, ))
            records = cur.fetchall()
            for row in records:
                print(row)
            return records
        except Error as e:
            print("Error fetching payroll:", e)
            return []
        finally:
            cur.close()
            con.close()
    def mark_salary_paid(self, payroll_id):
        con = get_connection()
        if not con:
            return False
        try:
            cur = con.cursor()
            query = """UPDATE payroll
            SET payment_status = 'PAID', payment_date = CURDATE()
            WHERE payroll_id = %s"""
            cur.execute(query, (payroll_id, ))
            con.commit()
            if cur.rowcount > 0:
                print("Salary marked as paid")
                return True
            else:
                print("payroll id not found")
                return False
        except Error as e:
            print("Error updating payment_status:", e)
            return False
        finally:
            cur.close()
            con.close()
if __name__ == "__main__":
    pm = PayrollManager()
    pm.generate_payroll(1, 12, 2026) 
    pm.generate_payroll(1, 12, 2026) 
    pm.mark_salary_paid(1) 
    pm.view_payroll(1) 
    print(pm.calculate_salary(1, 12, 2026))
