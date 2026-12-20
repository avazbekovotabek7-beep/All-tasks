
create database Pc_java;
use Pc_java;

CREATE TABLE kompyuter (
    id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    brand VARCHAR(50),
    model VARCHAR(50),
    cpu VARCHAR(50),
    frequency Decimal(2, 1),
    ram INT,
    os VARCHAR(50),
    price INT
);

insert into kompyuter(brand, model, cpu, frequency, ram, os, price) values
('Apple', 'MacBook Pro 14', 'Apple M1', 3.2, 16, 'macOS', 2400),
('Apple', 'MacBook Pro 13', 'Apple M1', 3.2, 8, 'macOS', 1700),
('Apple', 'MacBook Air', 'Apple M1', 3.2, 8, 'macOS', 1200),
('Apple', 'MacBook Air Lite', 'Apple M1', 3.2, 4, 'macOS', 1000),
('Dell', 'XPS 13', 'Intel Core i7', 4.7, 16, 'Windows 11', 1800),
('Dell', 'Inspiron 15', 'Intel Core i5', 4.2, 8, 'Windows 10', 800),
('Dell', 'Latitude 5420', 'Intel Core i5', 4.4, 16, 'Windows 11', 1300),
('Dell', 'Vostro 3510', 'Intel Core i3', 3.4, 4, 'Windows 10', 550),
('HP', 'Pavilion 15', 'Intel Core i5', 4.2, 8, 'Windows 10', 750),
('HP', 'Envy 13', 'Intel Core i7', 4.8, 16, 'Windows 11', 1600),
('HP', 'ProBook 450', 'AMD Ryzen 5', 4.2, 8, 'Windows 11', 900),
('HP', '250 G8', 'Intel Core i3', 3.3, 4, 'Windows 10', 500),
('Lenovo', 'ThinkPad T14', 'AMD Ryzen 5', 4.2, 16, 'Ubuntu', 1100),
('Lenovo', 'IdeaPad 3', 'AMD Ryzen 5', 4.0, 8, 'Ubuntu', 650),
('Lenovo', 'ThinkPad X1', 'Intel Core i7', 5.0, 16, 'Windows 11', 2500),
('Lenovo', 'V15', 'Intel Core i3', 3.2, 2, 'Windows 10', 400),
('Asus', 'VivoBook 15', 'Intel Core i3', 3.4, 4, 'Windows 10', 500),
('Asus', 'ZenBook 14', 'Intel Core i7', 4.7, 16, 'Windows 11', 1500),
('Asus', 'TUF A15', 'AMD Ryzen 5', 4.2, 8, 'Windows 11', 1000),
('Asus', 'ExpertBook B1', 'Intel Core i5', 4.2, 8, 'Windows 10', 850);


select * from kompyuter WHERE price = (select MAX(price)  from kompyuter );


select * from kompyuter WHERE price = (select MIN(price)  from kompyuter );

SELECT frequency from kompyuter where price BETWEEN 400 and 1000 and cpu like "%intel%";

SELECT COUNT(*) from kompyuter WHERE brand = "apple";

SELECT * from kompyuter WHERE brand = "asus" and os like "windows%" and ram = 8 order by price ASC