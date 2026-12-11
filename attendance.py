from database import get_connection
from mysql.connector import Error
class AttendanceManager:
    def mark_attendance(self, employee_id, attendance_date, status):
        con = get_connection()
        if not con:
            return False
        try:
            cur = con.cursor()
            query = """INSERT INTO attendance (employee_id, attendance_date, status) VALUES (%s, %s, %s)"""
            cur.execute(query, (employee_id, attendance_date, status))
            con.commit()
            print("Attendance marked successfully")
            return True
        except Error as e:
            if e.errno == 1062:
                print("Attendance already marked for this date.")
            else:
                print("Error marking attendance:", e)
            return False
        finally:
            cur.close()
            con.close()
    def view_attendance(self, employee_id):
        con = get_connection()
        if not con:
            return []
        try:
            cur = con.cursor()
            query = """SELECT a.attendance_id, e.employee_name, a.attendance_date, a.status FROM attendance a
            INNER JOIN employees e ON a.employee_id = e.employee_id
            WHERE a.employee_id = %s
            ORDER BY a.attendance_date ASC"""
            cur.execute(query, (employee_id,))
            records = cur.fetchall()
            for row in records:
                print(row)
            if not records:
                print("No attendance records found")
            return records
        except Error as e:
            print("Error fetching attendance:", e)
            return []
        finally:
            cur.close()
            con.close()
    def update_attendance(self, employee_id, attendance_date, new_status):
        con = get_connection()
        if not con:
            return False
        try:
            cur = con.cursor()
            query = """UPDATE attendance
            set status = %s
            Where employee_id = %s AND attendance_date = %s"""
            cur.execute(query, (new_status, employee_id, attendance_date))
            con.commit()
            if cur.rowcount > 0:
                print("Attendance updated successfully")
                return True
            else:
                print("Attendance record not found")
                return False
        except Error as e:
            print("Error updating attendance:", e)
            return False
        finally:
            cur.close()
            con.close()
    def get_monthly_attendance(self, employee_id, month, year):
        con = get_connection()
        if not con:
            return []
        try:
            cur = con.cursor()
            query = """SELECT attendance_date, status FROM attendance
            WHERE employee_id = %s AND MONTH(attendance_date) = %s AND YEAR(attendance_date) = %s
            ORDER BY attendance_date ASC"""
            cur.execute(query, (employee_id, month, year))
            records = cur.fetchall()
            return records
        except Error as e:
            print("Error fetching monthly attendance:", e)
            return []
        finally:
            cur.close()
            con.close()
    def calculate_present_days(self, employee_id, month, year):
        records = self.get_monthly_attendance(employee_id, month, year) 
        present_days = 0.0
        for row in records:
            status = row[1]
            if status in ('Present', 'Paid Leave'):
                present_days += 1.0
            elif status == 'Half Day':
                present_days += 0.5
        return present_days
    def calculate_absent_days(self, employee_id, month, year):
        records = self.get_monthly_attendance(employee_id, month, year)
        absent_days = 0.0
        for row in records:
            status = row[1]
            if status in ('Absent', 'Unpaid Leave'):
                absent_days += 1.0
            elif status == 'Half Day':
               absent_days += 0.5
        return absent_days
if __name__ == "__main__":
    att = AttendanceManager()
    att.mark_attendance(1, "2026-12-01", "Present")
    att.mark_attendance(1, "2026-12-02", "Half Day")
    att.mark_attendance(1, "2026-12-01", "Present")
    att.view_attendance(1)
    print("Present Days:", att.calculate_present_days(1, 12, 2026))
    print("Absent Days:", att.calculate_absent_days(1, 12, 2026))

            




