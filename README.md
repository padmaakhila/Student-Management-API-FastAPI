# Student Management REST API

## Overview

A RESTful API developed using FastAPI and Python to manage student records. The application provides endpoints to create, retrieve, update, and delete student information with JSON-based file storage.

## Features

- Create new student records
- Retrieve all students
- Retrieve a student by ID
- Update existing student information
- Delete student records
- Input validation using Pydantic
- HTTP error handling
- JSON file-based data persistence
- Interactive API documentation using Swagger UI

## Technologies Used

- Python
- FastAPI
- Pydantic
- JSON
- REST API
- Uvicorn

## Project Structure

```text
student-management-api-fastapi/
├── main.py
├── models.py
├── students.json
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/padmaakhila/student-management-api-fastapi.git
cd student-management-api-fastapi
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
uvicorn main:app --reload
```

The API will run locally at:

http://127.0.0.1:8000

## API Documentation

Interactive Swagger documentation:

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/students` | Create a student |
| GET | `/students` | Retrieve all students |
| GET | `/students/{student_id}` | Retrieve a student by ID |
| PUT | `/students/{student_id}` | Update a student |
| DELETE | `/students/{student_id}` | Delete a student |

## Example Request

### Create Student

**POST** `/students`

```json
{
  "id": 1,
  "name": "Rahul",
  "age": 21,
  "course": "Python",
  "email": "rahul@example.com"
}
```

## Storage

Student records are stored locally in a JSON file. This provides simple persistence without requiring a database server.

## Purpose

This project demonstrates backend API development, RESTful endpoint design, CRUD operations, Pydantic validation, exception handling, and file-based persistence using FastAPI.