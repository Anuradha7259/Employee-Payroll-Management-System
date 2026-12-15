CREATE DATABASE IF NOT EXISTS employee_payroll;

USE employee_payroll;

CREATE TABLE admin (admin_id int PRIMARY KEY auto_increment, username varchar(50) UNIQUE nOT NULL, password_hash varchar(255) NOT NULL);

CREATE TABLE departments (department_id INT PRIMARY KEY auto_increment, department_name varchar(100) UNIQUE NOT NULL, description varchar(255));

CREATE TABLE employees (employee_id INT PRIMARY KEY auto_increment, employee_name varchar(100) NOT NULL, email varchar(100) UNIQUE NOT NULL, mobile varchar(15), department_id INT, designation varchar(50), joining_date DATE, basic_salary DECIMAL(10,2) NOT NULL, address varchar(255), status varchar(20) DEFAULT 'ACTIVE', 
FOREIGN KEY (department_id) REFERENCES departments(department_id));

CREATE TABLE attendance (attendance_id INT PRIMARY KEY auto_increment, employee_id INT NOT NULL, attendance_date DATE NOT NULL, status varchar(20) NOT NULL,UNIQUE(employee_id, attendance_date),
FOREIGN KEY (employee_id) REFERENCES employees(employee_id));

CREATE TABLE bonuses (bonus_id INT PRIMARY KEY auto_increment, employee_id INT NOT NULL, bonus_type varchar(50) NOT NULL, bonus_amount DECIMAL(10,2) NOT NULL, bonus_month INT NOT NULL, bonus_year INT NOT NULL, description varchar(255),
FOREIGN KEY (employee_id) REFERENCES employees(employee_id));

CREATE TABLE deductions (deduction_id INT PRIMARY KEY auto_increment, employee_id INT NOT NULL, deduction_type varchar(50) NOT NULL, deduction_amount DECIMAL(10,2) NOT NULL, deduction_month INT NOT NULL, deduction_year INT NOT NULL, description varchar(255),
FOREIGN KEY (employee_id) REFERENCES employees(employee_id));

CREATE TABLE payroll (payroll_id INT PRIMARY KEY auto_increment, employee_id INT NOT NULL, payroll_month INT NOT NULL, payroll_year INT NOT NULL, basic_salary DECIMAL(10,2) NOT NULL, working_days INT NOT NULL, present_days DECIMAL(5,2) NOT NULL, absent_days DECIMAL(5,2) NOT NULL, bonus DECIMAL(10,2) DEFAULT 0.00, absent_deduction DECIMAL(10,2) DEFAULT 0.00, other_deductions DECIMAL(10,2) DEFAULT 0.00, gross_salary DECIMAL(10,2) NOT NULL, net_salary DECIMAL(10,2) NOT NULL, payment_status varchar(20) DEFAULT 'pending', payment_date DATE, UNIQUE (employee_id, payroll_month, payroll_year), 
FOREIGN KEY (employee_id) REFERENCES employees(employee_id));

INSERT INTO departments (department_name, description)
values ('IT', 'Information Technology'), ('HR', 'Human Resource'), ('Finance', 'Finance dept'), ('Marketing', 'Marketing dept'), ('Sales', 'Sales dept');

INSERT INTO admin (username, password_hash)
values ('admin', 'admin123');


CREATE TABLE IF NOT EXISTS salary_history (
    history_id INT PRIMARY KEY AUTO_INCREMENT,
    employee_id INT NOT NULL,
    old_salary DECIMAL(10, 2) NOT NULL,
    new_salary DECIMAL(10, 2) NOT NULL,
    effective_date DATE NOT NULL,
    reason VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (employee_id) REFERENCES employees(employee_id)
);



