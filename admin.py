from database import get_connection
class AdminManager:
    def verify_login(self, username, password):
        con = get_connection()
        if not con: return False
        try:
            cur = con.cursor()
            query = """SELECT admin_id FROM admin
            WHERE username = %s and password_hash = %s"""
            cur.execute(query, (username, password))
            result = cur.fetchone()
            return result is not None
        finally:
            cur.close()
            con.close()
    def login(self):
        username = input("Enter admin username: ")
        password = input("Enter admin password: ")
        if self.verify_login(username, password):
            print("Login successfull")
            return True
        else:
            print("Invalid login credentials")
            return False
    def change_password(self, username, old_password, new_password):
        if not self.verify_login(username, old_password):
            print("old_passowrd is incorrect")
            return False
        con = get_connection()
        if not con:
            return False
        try:
            cur = con.cursor()
            query = """UPDATE admin SET password_hash = %s WHERE username = %s"""
            cur.execute(query, (new_password, username))
            con.commit()
            print("password updated successfully")
            return True
        finally:
            cur.close()
            con.close()
if __name__ == "__main__":
    admin = AdminManager()
    admin.login()
        

