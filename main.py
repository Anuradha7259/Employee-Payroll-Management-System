from admin import AdminManager
from employee import EmployeeManager
from attendance import AttendanceManager
from bonus import BonusManager
from deduction import DeductionManager
from payroll import PayrollManager
from salary_history import SalaryHistoryManager
from reports import ReportManager
def main():
    admin_mgr = AdminManager()
    emp_mgr = EmployeeManager()
    att_mgr = AttendanceManager()
    bonus_mgr = BonusManager()
    ded_mgr = DeductionManager()
    payroll_mgr = PayrollManager()
    history_mgr = SalaryHistoryManager()
    report_mgr = ReportManager()
    print("\n--- Employee Payroll Management System ---")
    if not admin_mgr.login():
        return
    while True:
        print("\n--- Main Menu ---")
        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search Employee")
        print("4. Update Employee")
        print("5. Delete / Deactivate Employee")
        print("6. Mark Daily Attendance")
        print("7. View Employee Attendance")
        print("8. Update Attendance")
        print("9. Add Bonus")
        print("10. Add Deduction")
        print("11. Generate Monthly Payroll")
        print("12. View Employee Payroll")
        print("13. Mark Salary as PAID")
        print("14. Record Salary Revision / Appraisal")
        print("15. View Salary History")
        print("16. Department-Wise Salary Report")
        print("17. Monthly Payroll Summary Report")
        print("18. Attendance Summary Report")
        print("19. Change Admin Password")
        print("0. Exit")
        choice = input("\nEnter your choice: ").strip()
        if choice == "1":
            name = input("Enter Employee Name: ")
            email = input("Enter Employee email id: ")
            mobile = input("Enter Employee mobile no: ")
            dept_id = int(input("Enter Employee dept_id: "))
            designation = input("Enter Employee designation: ")
            joining_date = input("Enter Employee joining_date: ")
            basic_salary = float(input("Enter employee basic salary:"))
            address = input("Enter employee address: ")
            emp_mgr.add_employee(name, email, mobile, dept_id, designation, joining_date, basic_salary, address)
        elif choice == "2":
            emp_mgr.view_employee()

        elif choice == "3":
            keyword = input("Enter Name or Employee ID: ")
            emp_mgr.search_employee(keyword)

        elif choice == "4":
            emp_id = int(input("Employee ID: "))
            designation = input("New Designation: ")
            basic_salary = float(input("New Basic Salary: "))
            address = input("New Address: ")
            emp_mgr.update_employee(emp_id, designation, basic_salary, address)

        elif choice == "5":
            emp_id = int(input("Employee ID: "))
            emp_mgr.delete_employee(emp_id)

        elif choice == "6":
            emp_id = int(input("Employee ID: "))
            att_date = input("Date (YYYY-MM-DD): ")
            status = input("Status (Present/Half Day/Absent/Paid Leave/Unpaid Leave): ")
            att_mgr.mark_attendance(emp_id, att_date, status)

        elif choice == "7":
            emp_id = int(input("Employee ID: "))
            att_mgr.view_attendance(emp_id)

        
        elif choice == "8":
            emp_id = int(input("Employee ID: "))
            att_date = input("Date (YYYY-MM-DD): ")
            new_status = input("New Status: ")
            att_mgr.update_attendance(emp_id, att_date, new_status)

        elif choice == "9":
            emp_id = int(input("Employee ID: "))
            b_type = input("Bonus Type: ")
            amount = float(input("Bonus Amount: "))
            month = int(input("Month (1-12): "))
            year = int(input("Year: "))
            desc = input("Description: ")
            bonus_mgr.add_bonus(emp_id, b_type, amount, month, year, desc)

        elif choice == "10":
            emp_id = int(input("Employee ID: "))
            d_type = input("Deduction Type: ")
            amount = float(input("Deduction Amount: "))
            month = int(input("Month (1-12): "))
            year = int(input("Year: "))
            desc = input("Description: ")
            ded_mgr.add_deduction(emp_id, d_type, amount, month, year, desc)

        elif choice == "11":
            emp_id = int(input("Employee ID: "))
            month = int(input("Payroll Month (1-12): "))
            year = int(input("Payroll Year: "))
            payroll_mgr.generate_payroll(emp_id, month, year)

        elif choice == "12":
            emp_id = int(input("Employee ID: "))
            payroll_mgr.view_payroll(emp_id)

        elif choice == "13":
            payroll_id = int(input("Payroll ID: "))
            payroll_mgr.mark_salary_paid(payroll_id)

        elif choice == "14":
            emp_id = int(input("Employee ID: "))
            new_salary = float(input("New Basic Salary: "))
            eff_date = input("Effective Date (YYYY-MM-DD): ")
            reason = input("Reason for Revision: ")
            history_mgr.record_salary_change(emp_id, new_salary, eff_date, reason)

        elif choice == "15":
            emp_id = int(input("Employee ID: "))
            history_mgr.view_salary_history(emp_id)

        elif choice == "16":
            report_mgr.department_salary_report()

        elif choice == "17":
            month = int(input("Month (1-12): "))
            year = int(input("Year: "))
            report_mgr.monthly_payroll_report(month, year)

        elif choice == "18":
            month = int(input("Month (1-12): "))
            year = int(input("Year: "))
            report_mgr.attendance_summary_report(month, year)

        elif choice == "19":
            username = input("Admin Username: ")
            old_pwd = input("Current Password: ")
            new_pwd = input("New Password: ")
            admin_mgr.change_password(username, old_pwd, new_pwd)

        elif choice == "0":
            print("Exiting system. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number from 0 to 19.")
if __name__ == "__main__":
    main()