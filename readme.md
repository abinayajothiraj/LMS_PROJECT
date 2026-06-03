# Learning Management System (LMS)

## Overview

A backend Learning Management System (LMS) built using FastAPI, Python, MySQL, and SQLAlchemy.

The application allows management of users, courses, lessons, and student enrollments through RESTful APIs.

## Features

* User Management

  * Create Users
  * View Users

* Course Management

  * Create Courses
  * View Courses
  * Update Courses
  * Delete Courses

* Lesson Management

  * Create Lessons
  * View Lessons

* Enrollment Management

  * Enroll Students in Courses
  * View Enrollments

## Tech Stack

* Python
* FastAPI
* SQLAlchemy ORM
* MySQL
* Pydantic
* Swagger UI

## Database Tables

### Users

* id
* name
* email

### Courses

* id
* title
* description
* teacher_id

### Lessons

* id
* title
* content
* course_id

### Enrollments

* id
* student_id
* course_id

## Project Structure

```text
lms_project/
│
├── database.py
├── models.py
├── schemas.py
├── crud.py
├── main.py
└── README.md
```

## API Endpoints

### Users

| Method | Endpoint |
| ------ | -------- |
| POST   | /users   |
| GET    | /users   |

### Courses

| Method | Endpoint      |
| ------ | ------------- |
| POST   | /courses      |
| GET    | /courses      |
| PUT    | /courses/{id} |
| DELETE | /courses/{id} |

### Lessons

| Method | Endpoint |
| ------ | -------- |
| POST   | /lessons |
| GET    | /lessons |

### Enrollments

| Method | Endpoint     |
| ------ | ------------ |
| POST   | /enroll      |
| GET    | /enrollments |

## Running the Project

1. Clone the repository

```bash
git clone <repository-url>
```

2. Install dependencies

```bash
pip install fastapi uvicorn sqlalchemy pymysql
```

3. Create MySQL database

```sql
CREATE DATABASE lms_db;
```

4. Configure database connection in database.py

```python
DATABASE_URL = "mysql+pymysql://root:password@localhost/lms_db"
```

5. Run the application

```bash
uvicorn main:app --reload
```

6. Open Swagger UI

```text
http://127.0.0.1:8000/docs
```

## Future Enhancements

* JWT Authentication
* Role-Based Access Control
* Quiz Management
* Progress Tracking
* File Upload Support
