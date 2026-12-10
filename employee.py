from database import get_connection
from mysql.connector import Error
class EmployeeManager:
    def add_employee(self, name, email, mobile, department_id, designation, joining_date, basic_salary, address):
        con = get_connection()
        if not con: return False
        try:
            cur = con.cursor()
            query = """INSERT INTO employees (employee_name, email, mobile, department_id, designation, joining_date, basic_salary, address) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"""
            data = (name, email, mobile, department_id, designation, joining_date, basic_salary, address)
            cur.execute(query, data)
            con.commit()
            print("Employee added successfully")
            return True
        except Error as e:
            print("Error adding employee:", e)
            return False
        finally:
            cur.close()
            con.close()
    def view_employee(self):
        con = get_connection()
        if not con:
            return []
        try:
            cur = con.cursor()
            query = """SELECT e.employee_id, e.employee_name, e.email, e.mobile, d.department_name, e.designation, e.joining_date, e.basic_salary, e.status FROM employees e 
            INNER JOIN departments d ON e.department_id = d.department_id
            ORDER BY e.employee_id ASC;"""
            cur.execute(query)
            records = cur.fetchall()
            if not records:
                print("No employee recods found")
                return []
            for row in records:
                print(row)
            return records
        except Error as e:
            print("Error fetching employees:", e)
            return []
        finally:
            cur.close()
            con.close()
    def update_employee(self, employee_id, designation, basic_salary, address):
        con = get_connection()
        if not con:
            return False
        try:
            cur = con.cursor()
            query = """UPDATE employees SET designation = %s, basic_salary = %s, address = %s WHERE employee_id = %s"""
            data = (designation, basic_salary, address, employee_id)
            cur.execute(query, data)
            con.commit()
            if cur.rowcount > 0:
                print("Employee updated successfully")
            else:
                print("Employee ID not found")
        except Error as e:
            print("Error updating employee:", e)
            return False
        finally:
            cur.close()
            con.close()
    def delete_employee(self, employee_id):
        con = get_connection()
        if not con:
            return False
        try:
            cur = con.cursor()
            query = """DELETE FROM employees WHERE employee_id = %s"""
            cur.execute(query, (employee_id,))
            con.commit()
            if cur.rowcount > 0:
                print("Employee deleted successfully")
                return True
            else:
                print("Employee ID not found")
                return False
        except Error as e:
            if e.errno == 1451:
                query = """UPDATE employees SET status = 'INACTIVE' WHERE employee_id = %s"""
                cur.execute(query, (employee_id,))
                con.commit()
                print("Employee has linked records: status set to INACTIVE")
                return True
            else:
                print("Error deleting employee:", e)
                return False
        finally:
            cur.close()
            con.close()
    def search_employee(self, keyword):
        con = get_connection()
        if not con:
            return []
        try:
            cur = con.cursor()
            query = """SELECT e.employee_id, e.employee_name, e.email, e.mobile, d.department_name,
            e.designation, e.joining_date, e.basic_salary, e.status
            FROM employees e 
            INNER JOIN departments d ON e.department_id = d.department_id 
            WHERE e.employee_name LIKE %s OR CAST(e.employee_id AS CHAR) = %s"""
            cur.execute(query, (f"%{keyword}%", str(keyword)))
            records = cur.fetchall()
            if not records:
                print("No matching employee found")
                return []
            for row in records:
                print(row)
            return records
        except Error as e:
            print("Error searching employee:", e)
            return []
        finally:
            cur.close()
            con.close()
if __name__ == "__main__":
    emp = EmployeeManager()
    emp.search_employee("Anuradha")
    emp.update_employee(1, "Senior Data Analyst", 35000, "Pune")
    emp.view_employee()



    