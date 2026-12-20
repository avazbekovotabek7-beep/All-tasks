drop DATABASE if EXISTS library_db;
create DATABASE library_db;
use library_db;

CREATE TABLE books (
    id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(130), 
    auther VARCHAR(60),
    pages INT,
    published_year INT,
    languages VARCHAR(60),
    isbn BIGINT
);

INSERT INTO books(title, auther, pages, published_year, languages, isbn )  VALUES
('The Great Gatsby', 'F. Scott Fitzgerald', 180, 1925, 'English', 9780743273565),
('1984', 'George Orwell', 328, 1949, 'English', 9780451524935),
('To''qson To''rt', 'George Orwell', 328, 1950, 'Uzbek', 9780451524942),
('Sariq Devona', 'Chingiz Aytmatov', 212, 1963, 'Uzbek', 9789981001325),
('Alkimyogar', 'Paulo Coelho', 208, 1988, 'Uzbek', 9780061122415),
('Don Quixote', 'Miguel de Cervantes', 863, 1605, 'Spanish', 9788491050897),
('Faust', 'Johann Wolfgang von Goethe', 464, 1808, 'German', 9783150000014),
('Siddhartha', 'Hermann Hesse', 152, 1922, 'German', 9780142437186),
('Les Miserables', 'Victor Hugo', 1463, 1862, 'French', 9782070409182),
('La Peste', 'Albert Camus', 308, 1947, 'French', 9782070360421) ;


SELECT * from books WHERE auther = 'George Orwell' and pages > 200 and published_year > 1950;

SELECT * from books where published_year BETWEEN 1900 and 2000 and LANGUAGEs = 'Spanish';

SELECT * FROM books WHERE languages IN ('Uzbek', 'English') ORDER BY isbn;