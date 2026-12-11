from database import get_connection
from mysql.connector import Error
class DeductionManager:
    def add_deduction(self, employee_id, deduction_type, deduction_amount, deduction_month, deduction_year, description):
        con = get_connection()
        if not con:
            return False
        try:
            cur = con.cursor()
            query = """INSERT INTO deductions (employee_id, deduction_type, deduction_amount, deduction_month, deduction_year, description)
            values (%s, %s, %s, %s, %s, %s)"""
            cur.execute(query, (employee_id, deduction_type, deduction_amount, deduction_month, deduction_year, description))
            con.commit()
            print("Deduction added successfully")
            return True
        except Error as e:
            print("Error adding deduction:", e)
            return False
        finally:
            cur.close()
            con.close()
    def view_deductions(self, employee_id):
        con = get_connection()
        if not con:
            return []
        try:
            cur = con.cursor()
            query = """SELECT d.deduction_id, d.deduction_type, d.deduction_amount, d.deduction_month, d.deduction_year, d.description FROM deductions d 
            INNER JOIN employees e ON d.employee_id = e.employee_id
            WHERE d.employee_id = %s
            ORDER BY d.deduction_year DESC, d.deduction_month DESC """
            cur.execute(query, (employee_id,))
            records = cur.fetchall()
            for row in records:
                print(row)
            return records
        except Error as e:
            print("Error fetching deductions:", e)
            return []
        finally:
            cur.close()
            con.close()
    def get_total_deduction(self, employee_id, month, year):
        con = get_connection()
        if not con:
            return 0.0
        try:
            cur = con.cursor()
            query = """SELECT COALESCE(SUM(deduction_amount), 0) FROM deductions
            WHERE employee_id = %s AND deduction_month = %s AND deduction_year = %s"""
            cur.execute(query, (employee_id, month, year))
            result = cur.fetchone()
            return float(result[0])
        except Error as e:
            print("Error calculating total deduction:", e)
            return 0.0
        finally:
            cur.close()
            con.close()
if __name__ == "__main__":
    dm = DeductionManager()
    dm.add_deduction(1, "Late Penalty", 500, 12, 2026, "Late arrivals in Dec")
    dm.view_deductions(1)
    print("Total Deduction:", dm.get_total_deduction(1, 12, 2026))

    
