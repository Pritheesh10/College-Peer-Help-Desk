-- School Peer Help Desk - Database Schema
CREATE DATABASE IF NOT EXISTS school_help_desk;
USE school_help_desk;

CREATE TABLE students (
    student_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    class VARCHAR(20),
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(100) NOT NULL
);

CREATE TABLE categories (
    category_id INT AUTO_INCREMENT PRIMARY KEY,
    category_name VARCHAR(100) UNIQUE NOT NULL
);

CREATE TABLE problems (
    problem_id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    category_id INT NOT NULL,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    status ENUM('Unsolved','Solved') DEFAULT 'Unsolved',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (category_id) REFERENCES categories(category_id)
);

CREATE TABLE volunteers (
    volunteer_id INT AUTO_INCREMENT PRIMARY KEY,
    problem_id INT NOT NULL,
    student_id INT NOT NULL,
    message VARCHAR(255),
    volunteered_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (problem_id) REFERENCES problems(problem_id),
    FOREIGN KEY (student_id) REFERENCES students(student_id)
);

CREATE TABLE ratings (
    rating_id INT AUTO_INCREMENT PRIMARY KEY,
    problem_id INT NOT NULL,
    helper_student_id INT NOT NULL,
    rating INT CHECK (rating BETWEEN 1 AND 5),
    feedback VARCHAR(255),
    rated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (problem_id) REFERENCES problems(problem_id),
    FOREIGN KEY (helper_student_id) REFERENCES students(student_id)
);

-- Some starter categories/subjects
INSERT INTO categories (category_name) VALUES
('Mathematics'), ('Science'), ('Computer Science'), ('English'), ('Social Studies');
