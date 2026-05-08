-- BrushUp Database Initialization
CREATE DATABASE IF NOT EXISTS brushup_db;
USE brushup_db;

-- Table for both Homeowners and Painters
CREATE TABLE Users (
    user_id INT PRIMARY KEY AUTO_INCREMENT,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('Homeowner', 'Painter') NOT NULL
);

-- Table for painting jobs posted by Homeowners
CREATE TABLE Projects (
    project_id INT PRIMARY KEY AUTO_INCREMENT,
    client_id INT,
    title VARCHAR(100) NOT NULL,
    description TEXT,
    budget DECIMAL(10, 2),
    status ENUM('Available', 'In Progress', 'Completed') DEFAULT 'Available',
    FOREIGN KEY (client_id) REFERENCES Users(user_id) ON DELETE CASCADE
);

-- Table for tracking which Painter is assigned to which Project
CREATE TABLE Bookings (
    booking_id INT PRIMARY KEY AUTO_INCREMENT,
    project_id INT,
    painter_id INT,
    booking_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (project_id) REFERENCES Projects(project_id) ON DELETE CASCADE,
    FOREIGN KEY (painter_id) REFERENCES Users(user_id) ON DELETE SET NULL
);
