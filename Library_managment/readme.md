# Library Management System

This project is a simple library system made using Python (Streamlit) and MySQL.
It helps to manage books, members and basic library operations like issuing and returning books.

In this project, I have created three main tables: books, members and book_issues. These tables are connected so that we can track which member has taken which book.

The application has two parts. One is a normal view where we can see all books, available copies, most borrowed books and currently issued books. It also shows some basic stats like total books and active issues.

The second part is the admin section. After login, the admin can add new books, add members, issue books to members and mark books as returned.

While issuing a book, the system checks if the book is available. When a book is returned, the available copies are updated. It also tracks due dates so we can identify overdue books.

This project helped me understand how database tables work together, how to use SQL queries, and how to connect a database with a simple user interface using Streamlit.
