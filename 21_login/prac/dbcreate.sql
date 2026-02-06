CREATE DATABASE create_login;
use create_login;

CREATE TABLE users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    password VARCHAR(64),
    salt VARCHAR(64),
    name VARCHAR(255),
    authority VARCHAR(1),
    created_at DATETIME,
    updated_at DATETIME
);