CREATE DATABASE stockanalytics;

USE stockanalytics;

CREATE TABLE analytics (

    id INT AUTO_INCREMENT PRIMARY KEY,

    symbol VARCHAR(20),

    price FLOAT,

    volume INT,

    timestamp DATETIME

);