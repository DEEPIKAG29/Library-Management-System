# Library Management System

## Overview
A desktop-based Library Management System built using Python (Tkinter) and MySQL.  
It is designed for librarians to manage students, books, and circulation activities efficiently.  
The system supports issuing and returning books, maintaining student records, managing book inventory, and calculating fines for late returns.

---

## Features

### Student Management
- Add new student records
- View individual student details
- Update student information
- Delete student records
- View all students in a table format

### Book Management
- Add new books to the library
- Update book details (name, quantity)
- Delete books (only if not issued)
- View all available books

### Book Issuing System
- Issue books to students
- Validate student and book availability
- Automatically reduce book quantity
- Track issue date and due date (14 days)

### Book Return System
- Return issued books
- Automatically calculate fine for late returns
- Update student fine records
- Restore book quantity after return

### Admin Functions
- Full control over student and book records
- Add, update, and delete books
- Manage issued and returned books

---

## Tech Stack
- Python 3
- Tkinter (GUI)
- MySQL (Database)
- PyMySQL (Database connector)
- PIL (Image handling)

---

## Database Structure

### Students Table
- roll_no (Primary Key)
- name
- father_name
- contact
- dob
- branch
- fine

### Books Table
- book_id (Primary Key)
- book_name
- isbn
- quantity

### Issued Books Table
- transaction_id (Primary Key)
- roll_no
- book_id
- issue_date
- last_date
- return_date

---

## Features Workflow

1. Add student details into the system  
2. Add books into inventory  
3. Issue books to students  
4. Track due dates (14 days limit)  
5. Return books and calculate fine automatically  
6. Manage records through admin options  

---

## Requirements

- Python 3.x
- MySQL Server
- Libraries:
  - pymysql
  - pillow

Install dependencies:
```bash
pip install pymysql pillow
