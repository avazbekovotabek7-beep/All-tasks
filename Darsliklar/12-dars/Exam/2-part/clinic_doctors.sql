CREATE DATABASE clinic_db;

USE clinic_db;

CREATE TABLE doctors (
    id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(150) NOT NULL,
    specialty VARCHAR(100) NOT NULL,
    experience_years INT NOT NULL,
    patients_count INT DEFAULT 0,
    monthly_salary DECIMAL(10,2) NOT NULL,
    department VARCHAR(100)
);

INSERT INTO doctors (full_name, specialty, experience_years,patients_count,monthly_salary,department) VALUES 
("Akmal Tursunov","Kardiolog", 7, 340, 16400000.00,"Statsionar"),
("Dilnoza Karimova","Nevrolog ", 5, 285, 13900000.00,"Poliklinika"),
("Bobur Ergashev","Pediatr", 4, 410, 11700000.00,"Poliklinika"),
("Shahnoza Aliyeva","Stomatolog", 3, 190, 10900000.00,"Diagnostika"),
("Ulug'bek Nazarov","Kardiolog", 11, 520, 21300000.00,"Statsionar"),
("Gulnora Saidova","Nevrolog", 9, 455, 18200000.00,"Diagnostika"),
("Javohir Rasulov","Pediatr", 2, 160, 9600000.00,"Statsionar"),
("Mohira Yuldasheva","Stomatolog ", 6, 375, 13100000.00,"Poliklinika"),
("Rustam Xolmatov","Kardiolog", 13, 610, 22800000.00,"Diagnostika"),
("Feruza Mahmudova","Nevrolog", 3, 205, 11200000.00,"Statsionar"),
("Anvar Sobirov","Pediatr", 8, 480, 15600000.00 ,"Diagnostika"),
("Nilufar Hamidova","Stomatolog", 10, 430, 17500000.00,"Poliklinika");

SELECT * FROM doctors;
SELECT * FROM doctors WHERE specialty = "Kardiolog";
SELECT * FROM doctors ORDER BY patients_count LIMIT 3;
SELECT * FROM doctors WHERE department = "Poliklinika";
SELECT AVG(monthly_salary) FROM doctors GROUP BY specialty;
