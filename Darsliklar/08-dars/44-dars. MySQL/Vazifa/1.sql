
create database MILLIY_TAOMLAR;
use MILLIY_TAOMLAR;

CREATE TABLE ovqat (
    id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    taom_nomi VARCHAR(64),
    taom_masalliqlari VARCHAR(300)
);

insert into ovqat(id, taom_nomi, taom_masalliqlari) values
(1, 'Palov', 'guruch, go''sht, sabzi, piyoz, yog'', zira'),
(2, 'Manti', 'xamir, go''sht, piyoz, qovoq, tuz, murch'),
(3, 'Somsa', 'xamir, go''sht, piyoz, yog'', tuz, zira'),
(4, 'Lag''mon', 'lag''mon xamiri, go''sht, sabzi, bolgar qalampiri, piyoz, kartoshka'),
(5, 'Shashlik', 'go''sht, piyoz, sirka, tuz, murch'),
(6, 'Sho''rva', 'go''sht, kartoshka, sabzi, piyoz, pomidor, ko''kat'),
(7, 'Mastava', 'guruch, go''sht, kartoshka, sabzi, piyoz, pomidor'),
(8, 'Dimlama', 'go''sht, kartoshka, sabzi, piyoz, karam, pomidor'),
(9, 'Norin', 'ot go''shti, xamir, piyoz, tuz, qora murch'),
(10, 'Chuchvara', 'xamir, qiyma, piyoz, tuz, murch');

select * from ovqat where taom_nomi like "%a" and taom_masalliqlari LIKE "%guruch%"