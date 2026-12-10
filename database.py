import mysql.connector
from mysql.connector import Error
import os
from dotenv import load_dotenv
load_dotenv()
def get_connection():
    try:
        con = mysql.connector.connect(host="localhost", user="root", password=os.getenv("DB_PASSWORD"), database="employee_payroll")
        return con
    except Error as e:
        print("Database connection failed", e)
        return None
if __name__ == "__main__":
        con = get_connection()
        if con and con.is_connected():
            print("connected to MYSQL successfylly")
            con.close()
