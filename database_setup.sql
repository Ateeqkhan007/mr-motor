-- Mr. Motor Database Setup Script
-- Run this script in MySQL to create the required database and tables

CREATE DATABASE IF NOT EXISTS mr_motor;
USE mr_motor;

-- Admin table
CREATE TABLE IF NOT EXISTS admin (
    id INT PRIMARY KEY AUTO_INCREMENT,
    admin_name VARCHAR(250),
    admin_email VARCHAR(250) UNIQUE,
    password VARCHAR(250)
);

-- Master table (for super admin access)
CREATE TABLE IF NOT EXISTS master (
    masterkey VARCHAR(500),
    name VARCHAR(250),
    password VARCHAR(500),
    admin VARCHAR(500)
);

-- User details table
CREATE TABLE IF NOT EXISTS userdetails (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(250),
    user_email VARCHAR(250) UNIQUE,
    password VARCHAR(500),
    hint VARCHAR(250),
    hint_type VARCHAR(100)
);

-- Brand table
CREATE TABLE IF NOT EXISTS brand (
    id VARCHAR(50) PRIMARY KEY,
    brand_name VARCHAR(100)
);

-- Car details table
CREATE TABLE IF NOT EXISTS car_details (
    id VARCHAR(100) PRIMARY KEY,
    brand VARCHAR(100),
    imgpath VARCHAR(500),
    ontestride TINYINT DEFAULT 0,
    price DECIMAL(10,2),
    cubic_Capacity INT,
    cylinders_count INT,
    engine_model VARCHAR(100),
    fueltype VARCHAR(50),
    mileage DECIMAL(5,2),
    transmission VARCHAR(50),
    color VARCHAR(50),
    cartype VARCHAR(50),
    tank_capacity DECIMAL(5,2),
    modelyear VARCHAR(10),
    Carname VARCHAR(100),
    imagecount INT,
    extensions JSON,
    kmdriven INT,
    seats INT,
    doors INT,
    drivetype VARCHAR(50),
    registerationstate VARCHAR(100),
    registerationYear VARCHAR(10),
    userid INT DEFAULT 0,
    bymrm TINYINT DEFAULT 1,
    FOREIGN KEY (userid) REFERENCES userdetails(id)
);

-- Employee table
CREATE TABLE IF NOT EXISTS employee (
    emp_id VARCHAR(50) PRIMARY KEY,
    emp_name VARCHAR(250),
    emp_email VARCHAR(250),
    password VARCHAR(250),
    phone VARCHAR(20)
);

-- Work allotment table
CREATE TABLE IF NOT EXISTS work_allotment (
    work_id INT PRIMARY KEY AUTO_INCREMENT,
    work_name VARCHAR(250),
    employee_id VARCHAR(50),
    work_discription TEXT,
    status BOOLEAN DEFAULT TRUE,
    Testride TINYINT DEFAULT 0,
    testride_id INT DEFAULT 0,
    allotment_date DATE,
    FOREIGN KEY (employee_id) REFERENCES employee(emp_id)
);

-- Book test rides table
CREATE TABLE IF NOT EXISTS booktestrides (
    id INT PRIMARY KEY AUTO_INCREMENT,
    car_id VARCHAR(100),
    status BOOLEAN DEFAULT TRUE,
    user_id INT,
    doorno VARCHAR(50),
    street VARCHAR(250),
    locality VARCHAR(250),
    City VARCHAR(100),
    State VARCHAR(100),
    Driverlicence VARCHAR(50),
    bookingdate DATE,
    testridedate DATE,
    `img path` VARCHAR(500),
    Active TINYINT DEFAULT 0,
    FOREIGN KEY (car_id) REFERENCES car_details(id),
    FOREIGN KEY (user_id) REFERENCES userdetails(id)
);

-- User test drives table
CREATE TABLE IF NOT EXISTS usertestdrives (
    id INT PRIMARY KEY,
    car_id VARCHAR(100),
    user_id INT,
    doorNo VARCHAR(50),
    street VARCHAR(250),
    locality VARCHAR(250),
    city VARCHAR(100),
    state VARCHAR(100),
    driverLicence VARCHAR(50),
    bookingdate DATE,
    testridedate DATE,
    testride_id INT,
    `drivers license image path with name` VARCHAR(500),
    FOREIGN KEY (car_id) REFERENCES car_details(id),
    FOREIGN KEY (user_id) REFERENCES userdetails(id),
    FOREIGN KEY (testride_id) REFERENCES booktestrides(id)
);

-- Insert sample data
-- Insert sample brands
INSERT IGNORE INTO brand (id, brand_name) VALUES 
('TOY', 'Toyota'),
('HON', 'Honda'),
('MAR', 'Maruti'),
('HYU', 'Hyundai'),
('BMW', 'BMW'),
('AUD', 'Audi'),
('MER', 'Mercedes');

-- Insert sample admin (password: admin123)
INSERT IGNORE INTO admin (admin_name, admin_email, password) VALUES 
('Admin User', 'admin@mrmotor.com', 'admin123');

-- Insert sample master user (you'll need to hash these passwords using the app's hashing function)
-- For now, using plain text - you should hash these using the password hashing endpoint
INSERT IGNORE INTO master (masterkey, name, password, admin) VALUES 
('master123', 'Master User', 'master123', 'admin@mrmotor.com');

-- Insert sample employee
INSERT IGNORE INTO employee (emp_id, emp_name, emp_email, password, phone) VALUES 
('EMP001', 'John Doe', 'john@mrmotor.com', 'emp123', '9876543210');

COMMIT;
