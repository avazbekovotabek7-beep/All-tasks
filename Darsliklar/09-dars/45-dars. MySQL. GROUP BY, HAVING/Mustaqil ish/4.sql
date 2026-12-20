CREATE TABLE income_stats(
    ->     id INT PRIMARY KEY AUTO_INCREMENT,
    ->     employee VARCHAR(50),
    ->     department VARCHAR(50),
    ->     salary INT
    -> );


INSERT INTO income_stats(employee, department, salary) VALUES
    -> ("Ali", "IT", 1200),
    -> ("Vali", "IT", 1500),
    -> ("Ulugbek", "IT", 1100),
    -> ("Madina", "HR", 800),
    -> ("Gulnoza", "HR", 900),
    -> ("Sardor", "Finance", 1600);

select department, MAX(salary) as total_salary from income_stats GROUP BY department;

select department, AVG(salary) as avg_salary from income_stats GROUP BY department HAVING avg_salary > 1000;

SELECT * FROM  income_stats WHERE  department = "IT"

SELECT department, COUNT(*) as employee_count FROM income_stats GROUP BY department;

select department, SUM(salary) as total_salary from income_stats WHERE department = "HR";