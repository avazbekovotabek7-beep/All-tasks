CREATE DATABASE IF NOT EXISTS test;
USE test;
DROP TABLE IF EXISTS sales_basic;
CREATE Table sales_basic (
    id INT PRIMARY KEY AUTO_INCREMENT,
    product VARCHAR(50),
    quantity INT,
    price INT
);

INSERT INTO sales_basic(product, quantity, price) VALUES
("Apple", 5, 3000),
("Apple", 2, 3000),
("Banana", 10, 2000),
("Banana", 3, 2000),
("Orange", 7, 2500),
("Orange", 4, 2500);

SELECT product, SUM(quantity) as total_qty from sales_basic GROUP BY product;

SELECT product, AVG(quantity) as avg_qty from sales_basic GROUP BY product;

SELECT product, SUM(quantity) as total_qty from sales_basic GROUP BY product HAVING total_qty > 5;

SELECT product, SUM(quantity * price) AS total_sum FROM sales_basic GROUP BY product HAVING total_sum > 6;