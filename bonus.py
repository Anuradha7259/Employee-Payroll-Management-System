from database import get_connection
from mysql.connector import Error
class BonusManager:
    def add_bonus(self, employee_id, bonus_type, bonus_amount, bonus_month, bonus_year, description):
        con = get_connection()
        if not con:
            return False
        try:
            cur = con.cursor()
            query = """INSERT INTO bonuses (employee_id, bonus_type, bonus_amount, bonus_month, bonus_year, description)
            VALUES (%s, %s, %s, %s, %s, %s)"""
            cur.execute(query, (employee_id, bonus_type, bonus_amount, bonus_month, bonus_year, description))
            con.commit()
            print("Bonus added successfully")
            return True
        except Error as e:
            print("Error adding bonus:", e)
            return False
        finally:
            cur.close()
            con.close()
    def view_bonuses(self, employee_id):
        con = get_connection()
        if not con:
            return []
        try:
            cur = con.cursor()
            query = """SELECT b.bonus_id, b.bonus_type, b.bonus_amount, b.bonus_month, b.bonus_year, b.description, e.employee_name FROM bonuses b
            INNER JOIN employees e ON b.employee_id = e.employee_id
            WHERE b.employee_id = %s
            ORDER BY b.bonus_year DESC, b.bonus_month DESC"""
            cur.execute(query, (employee_id,))
            records = cur.fetchall()
            for row in records:
                print(row)
            return records
        except Error as e:
            print("Error fetching bonuses:", e)
            return []
        finally:
            cur.close()
            con.close()
    def get_total_bonus(self, employee_id, month, year):
        con = get_connection()
        if not con:
            return 0.0
        try:
            cur = con.cursor()
            query = """SELECT COALESCE(SUM(bonus_amount), 0) FROM bonuses
            WHERE employee_id = %s AND bonus_month = %s AND bonus_year = %s"""
            cur.execute(query, (employee_id, month, year))
            result = cur.fetchone()
            return float(result[0])
        except Error as e:
            print("Error calculating total bonus:", e)
            return 0.0
        finally:
            cur.close()
            con.close()
if __name__ == "__main__":
    bm = BonusManager()
    bm.add_bonus(1, "Performance Bonus", 5000, 12, 2026, "Q4 Target Achieved")
    bm.view_bonuses(1)
    print("Total Bonus:", bm.get_total_bonus(1, 12, 2026))


