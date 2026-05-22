CREATE DATABASE library_system;
USE library_system;

CREATE TABLE books (
    book_id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(100),
    author VARCHAR(100),
    category VARCHAR(50),
    total_copies INT,
    available_copies INT
);

INSERT INTO books (title, author, category, total_copies, available_copies) VALUES
('Python Basics', 'John Doe', 'Programming', 10, 10),
('Data Structures', 'Mark Lee', 'Computer Science', 8, 8),
('Machine Learning', 'Andrew Ng', 'AI', 5, 5),
('Database Systems', 'Korth', 'DBMS', 7, 7);

CREATE TABLE members (
    member_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) UNIQUE,
    status ENUM('active', 'inactive')
);

INSERT INTO members (username, status) VALUES
('rahul', 'active'),
('rohit', 'active'),
('aman', 'active');


CREATE TABLE book_issues (
    issue_id INT AUTO_INCREMENT PRIMARY KEY,
    book_id INT,
    member_id INT,
    issue_date DATE,
    due_date DATE,
    return_date DATE,

    FOREIGN KEY (book_id) REFERENCES books(book_id),
    FOREIGN KEY (member_id) REFERENCES members(member_id)
);

SELECT * FROM book_issues;

Select * from books;
Select * from members;
DROP TABLE members;
DROP TABLE book_issues;

