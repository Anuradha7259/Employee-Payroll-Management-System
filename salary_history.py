from database import get_connection
from mysql.connector import Error
class SalaryHistoryManager:
    def record_salary_change(self, employee_id, new_salary, effective_date, reason):
        con = get_connection()
        if not con:
            return False
        try:
            cur = con.cursor()
            cur.execute("SELECT employee_name, basic_salary FROM employees WHERE employee_id = %s", (employee_id,))
            emp = cur.fetchone()
            if not emp:
                print("Employee not found.")
                return False
            emp_name = emp[0]
            old_salary = float(emp[1])
            insert_query = """INSERT INTO salary_history (employee_id, old_salary, new_salary, effective_date, reason)
            VALUES (%s, %s, %s, %s, %s)"""
            cur.execute(insert_query, (employee_id, old_salary, new_salary, effective_date, reason))
            update_query = "UPDATE employees SET basic_salary = %s WHERE employee_id = %s"
            cur.execute(update_query, (new_salary, employee_id))
            con.commit()
            print(f"Salary updated for {emp_name}: Rs. {old_salary:,.2f} -> Rs. {float(new_salary):,.2f}")
            return True
        except Error as e:
            con.rollback()
            print("Could not update salary:", e)
            return False
        finally:
            cur.close()
            con.close()
    def view_salary_history(self, employee_id):
        con = get_connection()
        if not con:
            return []
        try:
            cur = con.cursor()
            query = """SELECT s.history_id, e.employee_name, s.old_salary, s.new_salary, s.effective_date, s.reason FROM salary_history s
            INNER JOIN employees e ON s.employee_id = e.employee_id
            WHERE s.employee_id = %s
            ORDER BY s.effective_date DESC"""
            cur.execute(query, (employee_id ,))
            records = cur.fetchall()
            if not records:
                print("No salary revision history found")
                return []
            for row in records:
                print(f"ID: {row[0]} | {row[1]} | Old: Rs. {float(row[2]):,.2f} -> New: Rs. {float(row[3]):,.2f} | Date: {row[4]} | Reason: {row[5]}")
            return records
        except Error as e:
            print("Error fetching salary history:", e)
            return []
        finally:
            cur.close()
            con.close()

   






