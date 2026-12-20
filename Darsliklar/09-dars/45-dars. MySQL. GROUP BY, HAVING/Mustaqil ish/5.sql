USE test;
 CREATE TABLE transactions(
    ->     id INT PRIMARY KEY AUTO_INCREMENT,
    ->     user_name VARCHAR(50),
    ->     category VARCHAR(50),
    ->     amount INT
    -> );

 INSERT INTO transactions(user_name, category, amount) VALUES
    -> ("Aziz", "Food", 50),
    -> ("Aziz", "Food", 30),
    -> ("Aziz", "Tech", 400),
    -> ("Dilshod", "Food", 20),
    -> ("Dilshod", "Travel", 200),
    -> ("Shoxrux", "Tech", 900);

SELECT * FROM transactions;

SELECT amount from transactions WHERE category = "Tech";

SELECT user_name, MAX(AMOUNT) FROM  transactions GROUP BY user_name;

SELECT user_name, MAX(AMOUNT) FROM  transactions GROUP BY user_name HAVING MAX(amount) > 300;

select user_name from  transactions WHERE category in ("Food" and "Tech");