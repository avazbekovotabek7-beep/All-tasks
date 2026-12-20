USE test;
DROP TABLE IF EXISTS city_sales;


CREATE TABLE city_sales(
    id INT PRIMARY KEY AUTO_INCREMENT,
    city VARCHAR(50),
    product VARCHAR(50),
    amount INT
);

INSERT INTO city_sales(city, product, amount) VALUES
("Tashkent", "TV", 400),
("Tashkent", "TV", 700),
("Tashkent", "Phone", 500),
("Samarkand", "Phone", 600),
("Samarkand", "Laptop", 1500),
("Bukhara", "TV", 300);

SELECT city, SUM(amount) AS total_amount FROM city_sales GROUP BY city;

SELECT * FROM city_sales where  product = "TV";

SELECT city, SUM(amount) AS total_amount from city_sales GROUP BY city HAVING total_amount > 1000;

SELECT city, SUM(amount) AS total_tv FROM city_sales WHERE product = 'TV' GROUP BY city;

SELECT city, COUNT(DISTINCT product) AS product_count FROM city_sales GROUP BY city HAVING COUNT(DISTINCT product) >= 2;