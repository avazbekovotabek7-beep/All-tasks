CREATE DATABASE clinic_doctors;
USE clinic_doctors;
CREATE TABLE department (
     id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(150) NOT NULL,
    specialty VARCHAR(100) NOT NULL,
    experience_years INT NOT NULL,
    patients_count INT DEFAULT 0,
    monthly_salary DECIMAL(10,2) NOT NULL,
    department VARCHAR(100)
    );

INSERT INTO department (full_name, specialty, experience_years, patients_count, monthly_salary, department) VALUES
("Akmal Tursunov", "Kardiolog", 7, 340, 16400000.00, "Statsionar"),
("Dilnoza Karimova", "Nevrolog", 5, 285, 13900000.00, "Poliklinika"),
("Bobur Ergashev", "Pediatr ", 4, 410, 11700000.00, "Poliklinika"),
(" Shahnoza Aliyeva", "Stomatolog", 3, 190,  10900000.00 , " Diagnostika"),
(" Ulug'bek Nazarov ", "Kardiolog", 11, 520,  21300000.00, " Statsionar"),
(" Gulnora Saidova", "Nevrolog",  9, 455 , 18200000.00  , " Diagnostika"),
("Javohir Rasulov ", "Pediatr",  2,  160, 9600000.00 , " Statsionar"),
(" Mohira Yuldasheva", "Stomatolog", 6,  375, 13100000.00  , " Poliklinika"),
("Rustam Xolmatov  ", "Kardiolog", 13,  610,  22800000.00 , "Diagnostika "),
("Feruza Mahmudova  ", "Nevrolog", 3,  205, 11200000.00 , " Statsionar"),
(" Anvar Sobirov ", "Pediatr",  7,  480,  15600000.00 , " Diagnostika"),
("Nilufar Hamidova  ", "Stomatolog", 10,  430, 17500000.00  , "Poliklinika");
 
SELECT * FROM department WHERE specialty = "Kardiolog";

SELECT  full_name from department WHERE patients_count >= 480 ;

SELECT full_name from department WHERE department = "Poliklinika" ;

SELECT full_name, AVG(monthly_salary) as avg_salary FROM department GROUP BY full_name;