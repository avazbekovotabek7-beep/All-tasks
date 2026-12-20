USE test;
DROP TABLE IF EXISTS orders;


CREATE TABLE orders(
    id INT PRIMARY KEY AUTO_INCREMENT,
    product VARCHAR(50),
    order_year INT,
    price INT
);

INSERT INTO orders(product, order_year, price) VALUES
("Laptop", 2023, 1200),
("Laptop", 2023, 950),
("Laptop", 2024, 1500),
("Phone", 2023, 800),
("Phone", 2024, 900),
("Tablet", 2024, 600);

SELECT order_year, COUNT(*) as order_count from orders GROUP BY order_year;

SELECT product, AVG(price) from orders GROUP BY product;

SELECT COUNT(*) as year_count from orders where order_year = "2023" ;

SELECT product, SUM(price) as total_price from orders GROUP BY product HAVING total_price > 2000;

SELECT product, order_year, SUM(price) AS total_price from orders GROUP BY product, order_year ;