-- Create database if not exists
CREATE DATABASE IF NOT EXISTS blood_donor_finder;
USE blood_donor_finder;

-- Drop table if exists
DROP TABLE IF EXISTS donors;

-- Create donors table
CREATE TABLE donors (
    id INT AUTO_INCREMENT PRIMARY KEY,
    fullname VARCHAR(100) NOT NULL,
    age INT NOT NULL,
    gender VARCHAR(20) NOT NULL,
    blood_group VARCHAR(5) NOT NULL,
    phone VARCHAR(15) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    city VARCHAR(50) NOT NULL,
    address TEXT NOT NULL,
    last_donation DATE DEFAULT NULL,
    availability VARCHAR(20) NOT NULL DEFAULT 'Available',
    is_admin TINYINT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Insert sample records
-- Password for all accounts is 'password123'
-- Hash: scrypt:32768:8:1$MXkZMHClWJANUE8F$5ffc15150f0209710c4085f818833eff556e570db076465fafcee4ae64cf96d1fb44047487234bb7f92499e72f22da953f2457e6dfc0084bfb6ab4cd130d6fd2

INSERT INTO donors (fullname, age, gender, blood_group, phone, email, password, city, address, last_donation, availability, is_admin) VALUES
('Admin User', 30, 'Male', 'O+', '9876543210', 'admin@blooddonor.com', 'scrypt:32768:8:1$MXkZMHClWJANUE8F$5ffc15150f0209710c4085f818833eff556e570db076465fafcee4ae64cf96d1fb44047487234bb7f92499e72f22da953f2457e6dfc0084bfb6ab4cd130d6fd2', 'Mumbai', 'Admin Office, Colaba', '2026-01-15', 'Available', 1),
('Amit Sharma', 28, 'Male', 'A+', '9876543211', 'amit.sharma@email.com', 'scrypt:32768:8:1$MXkZMHClWJANUE8F$5ffc15150f0209710c4085f818833eff556e570db076465fafcee4ae64cf96d1fb44047487234bb7f92499e72f22da953f2457e6dfc0084bfb6ab4cd130d6fd2', 'Mumbai', 'Flat 402, Shanti Vihar, Andheri West', '2026-04-10', 'Available', 0),
('Priya Patel', 24, 'Female', 'O-', '9876543212', 'priya.patel@email.com', 'scrypt:32768:8:1$MXkZMHClWJANUE8F$5ffc15150f0209710c4085f818833eff556e570db076465fafcee4ae64cf96d1fb44047487234bb7f92499e72f22da953f2457e6dfc0084bfb6ab4cd130d6fd2', 'Delhi', 'H-12, Green Park Main', '2026-05-01', 'Available', 0),
('Rahul Verma', 35, 'Male', 'B+', '9876543213', 'rahul.verma@email.com', 'scrypt:32768:8:1$MXkZMHClWJANUE8F$5ffc15150f0209710c4085f818833eff556e570db076465fafcee4ae64cf96d1fb44047487234bb7f92499e72f22da953f2457e6dfc0084bfb6ab4cd130d6fd2', 'Bangalore', '56, 4th Cross, Koramangala', '2026-03-20', 'Unavailable', 0),
('Sneha Rao', 29, 'Female', 'AB+', '9876543214', 'sneha.rao@email.com', 'scrypt:32768:8:1$MXkZMHClWJANUE8F$5ffc15150f0209710c4085f818833eff556e570db076465fafcee4ae64cf96d1fb44047487234bb7f92499e72f22da953f2457e6dfc0084bfb6ab4cd130d6fd2', 'Bangalore', '102, Prestige Heights, Whitefield', '2026-02-18', 'Available', 0),
('Vikram Singh', 42, 'Male', 'A-', '9876543215', 'vikram.singh@email.com', 'scrypt:32768:8:1$MXkZMHClWJANUE8F$5ffc15150f0209710c4085f818833eff556e570db076465fafcee4ae64cf96d1fb44047487234bb7f92499e72f22da953f2457e6dfc0084bfb6ab4cd130d6fd2', 'Chennai', '24, TTK Road, Alwarpet', '2025-12-25', 'Available', 0),
('Ananya Sen', 26, 'Female', 'O+', '9876543216', 'ananya.sen@email.com', 'scrypt:32768:8:1$MXkZMHClWJANUE8F$5ffc15150f0209710c4085f818833eff556e570db076465fafcee4ae64cf96d1fb44047487234bb7f92499e72f22da953f2457e6dfc0084bfb6ab4cd130d6fd2', 'Kolkata', '15B, Lake Road, Ballygunge', '2026-05-15', 'Available', 0),
('Siddharth Nair', 31, 'Male', 'B-', '9876543217', 'siddharth.nair@email.com', 'scrypt:32768:8:1$MXkZMHClWJANUE8F$5ffc15150f0209710c4085f818833eff556e570db076465fafcee4ae64cf96d1fb44047487234bb7f92499e72f22da953f2457e6dfc0084bfb6ab4cd130d6fd2', 'Hyderabad', 'Plot 89, Jubilee Hills', NULL, 'Available', 0),
('Pooja Joshi', 22, 'Female', 'A+', '9876543218', 'pooja.joshi@email.com', 'scrypt:32768:8:1$MXkZMHClWJANUE8F$5ffc15150f0209710c4085f818833eff556e570db076465fafcee4ae64cf96d1fb44047487234bb7f92499e72f22da953f2457e6dfc0084bfb6ab4cd130d6fd2', 'Pune', 'Apartment 304, Orchid Residency, Kothrud', '2026-04-22', 'Unavailable', 0),
('Rohan Das', 33, 'Male', 'AB-', '9876543219', 'rohan.das@email.com', 'scrypt:32768:8:1$MXkZMHClWJANUE8F$5ffc15150f0209710c4085f818833eff556e570db076465fafcee4ae64cf96d1fb44047487234bb7f92499e72f22da953f2457e6dfc0084bfb6ab4cd130d6fd2', 'Delhi', '45, Vikas Marg, Laxmi Nagar', '2026-01-10', 'Available', 0),
('Neha Gupta', 27, 'Female', 'O+', '9876543220', 'neha.gupta@email.com', 'scrypt:32768:8:1$MXkZMHClWJANUE8F$5ffc15150f0209710c4085f818833eff556e570db076465fafcee4ae64cf96d1fb44047487234bb7f92499e72f22da953f2457e6dfc0084bfb6ab4cd130d6fd2', 'Mumbai', 'Building C-12, Sector 15, Vashi', '2026-03-05', 'Available', 0);
