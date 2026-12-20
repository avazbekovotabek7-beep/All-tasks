drop DATABASE if EXISTS UNIVERSITET;
create DATABASE UNIVERSITET;
use UNIVERSITET;

CREATE TABLE talaba (
    id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    talaba_ismi VARCHAR(60),
    talaba_kursi INT,
    talaba_stipendiyasi INT
);

INSERT INTO talaba(talaba_ismi, talaba_kursi, talaba_stipendiyasi) VALUES
('Aziz', 1, 500000),
('Dilnoza', 1, 550000),
('Jasur', 2, 600000),
('Malika', 2, 650000),
('Sardor', 2, 700000),
('Nodira', 3, 750000),
('Bobur', 3, 800000),
('Zilola', 3, 850000),
('Otabek', 4, 900000),
('Madina', 4, 1000000);


DELETE FROM talaba WHERE talaba_kursi = 4;

UPDATE talaba  SET talaba_kursi = talaba_kursi + 1;

SELECT talaba_kursi, COUNT(*) AS talabalar_soni from talaba GROUP BY talaba_kursi;