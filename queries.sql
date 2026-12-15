-- ============================================================================
-- Analytical & Operational SQL Queries for Employee Payroll Management System
-- ============================================================================

USE employee_payroll;

-- 1. Department-Wise Headcount, Total Salary Budget & Average Salary
SELECT 
    d.department_name,
    COUNT(e.employee_id) AS active_employees,
    COALESCE(SUM(e.basic_salary), 0) AS total_basic_salary,
    COALESCE(AVG(e.basic_salary), 0) AS average_salary
FROM departments d
LEFT JOIN employees e 
    ON d.department_id = e.department_id 
    AND e.status = 'ACTIVE'
GROUP BY d.department_name
ORDER BY total_basic_salary DESC;

-- 2. Monthly Company Payroll Summary (Gross, Deductions & Net Payout)
SELECT 
    payroll_year,
    payroll_month,
    COUNT(payroll_id) AS payrolls_processed,
    COALESCE(SUM(gross_salary), 0) AS total_gross_salary,
    COALESCE(SUM(absent_deduction + other_deductions), 0) AS total_deductions,
    COALESCE(SUM(net_salary), 0) AS total_net_payout
FROM payroll
GROUP BY payroll_year, payroll_month
ORDER BY payroll_year DESC, payroll_month DESC;

-- 3. Monthly Employee Attendance Breakdown (Present, Half Day & Absent Counts)
SELECT 
    e.employee_id,
    e.employee_name,
    d.department_name,
    SUM(CASE WHEN a.status = 'Present' THEN 1 ELSE 0 END) AS present_days,
    SUM(CASE WHEN a.status = 'Half Day' THEN 1 ELSE 0 END) AS half_days,
    SUM(CASE WHEN a.status IN ('Absent', 'Unpaid Leave') THEN 1 ELSE 0 END) AS absent_days
FROM employees e
INNER JOIN departments d ON e.department_id = d.department_id
LEFT JOIN attendance a ON e.employee_id = a.employee_id
WHERE e.status = 'ACTIVE'
GROUP BY e.employee_id, e.employee_name, d.department_name
ORDER BY e.employee_id ASC;

-- 4. Employee Salary Revision & Appraisal Audit Log
SELECT 
    s.history_id,
    e.employee_name,
    d.department_name,
    s.old_salary,
    s.new_salary,
    (s.new_salary - s.old_salary) AS increment_amount,
    s.effective_date,
    s.reason
FROM salary_history s
INNER JOIN employees e ON s.employee_id = e.employee_id
INNER JOIN departments d ON e.department_id = d.department_id
ORDER BY s.effective_date DESC;
