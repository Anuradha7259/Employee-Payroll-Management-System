from database import get_connection
from mysql.connector import Error
class ReportManager:
    def department_salary_report(self):
        con = get_connection()
        if not con:
            return []
        try:
            cur = con.cursor()
            query = """SELECT d.department_name, COUNT(e.employee_id) AS emp_count, COALESCE(SUM(e.basic_salary), 0) AS total_salary, COALESCE(AVG(e.basic_salary), 0) AS avg_salary FROM departments d
            LEFT JOIN employees e ON d.department_id = e.department_id AND e.status = 'ACTIVE'
            GROUP BY d.department_name
            ORDER BY total_salary DESC"""
            cur.execute(query)
            records = cur.fetchall()
            print("Department wise salary summary")
            for row in records:
                print(f"Dept: {row[0]} | Employees: {row[1]} | Total Basic: Rs. {float(row[2]):,.2f} | Avg Salary: Rs. {float(row[3]):,.2f}")
            return records
        except Error as e:
            print("Error generating department report:", e)
            return []
        finally:
            cur.close()
            con.close()
    def monthly_payroll_report(self, month, year):
        con = get_connection()
        if not con:
            return None
        try:
            cur = con.cursor()
            query = """SELECT COUNT(payroll_id), COALESCE(SUM(gross_salary), 0), COALESCE(SUM(absent_deduction + other_deductions), 0), COALESCE(SUM(net_salary), 0) FROM payroll
            WHERE payroll_month = %s AND payroll_year = %s"""
            cur.execute(query, (month, year))
            row = cur.fetchone()
            print(f"\n--- Payroll Summary ({month}/{year}) ---")
            print(f"Payrolls Processed: {row[0]} | Total Gross: Rs. {float(row[1]):,.2f} | Total Deductions: Rs. {float(row[2]):,.2f} | Total Net Paid: Rs. {float(row[3]):,.2f}")
            return row
        except Error as e:
            print("Error generating payroll report:", e)
            return None
        finally:
            cur.close()
            con.close()
    def attendance_summary_report(self, month, year):
            con = get_connection()
            if not con:
                return []
            try:
                cur = con.cursor()
                query = """SELECT e.employee_id, e.employee_name, 
                SUM(CASE WHEN a.status = 'Present' THEN 1 ELSE 0 END) AS present_cnt,
                SUM(CASE WHEN a.status = 'Half Day' THEN 1 ELSE 0 END) AS half_day_cnt,
                SUM(CASE WHEN a.status IN ('Absent', 'Unpaid Leave') THEN 1 ELSE 0 END) AS absent_cnt
                FROM employees e
                LEFT JOIN attendance a ON e.employee_id = a.employee_id
                AND MONTH(a.attendance_date) = %s AND YEAR(a.attendance_date) = %s
                WHERE e.status = 'ACTIVE'
                GROUP BY e.employee_id, e.employee_name
                ORDER BY e.employee_id ASC"""
                cur.execute(query, (month, year))
                records = cur.fetchall()
                for row in records:
                    print(f"ID: {row[0]} | {row[1]} | Present: {row[2]} | Half Days: {row[3]} | Absent/Unpaid: {row[4]}")
                return records
            except Error as e:
                print("Error generating attendance report:", e)
                return []
            finally:
                cur.close()
                con.close()



    
    


