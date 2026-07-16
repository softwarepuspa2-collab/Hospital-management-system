CREATE DATABASE IF NOT EXISTS hospital;

USE hospital;

CREATE TABLE patients (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    age INT,
    disease VARCHAR(100)
);

INSERT INTO patients(name, age, disease)
VALUES
('Rahul',22,'Fever'),
('Anita',28,'Cold');
