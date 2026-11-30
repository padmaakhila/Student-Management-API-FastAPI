from fastapi import FastAPI, HTTPException
from models import Student
import json
import os

app = FastAPI()

FILE = "students.json"


# Load students from file
def load_students():

    if not os.path.exists(FILE):
        return {}

    with open(FILE, "r") as file:
        return json.load(file)


# Save students to file
def save_students(students):

    with open(FILE, "w") as file:
        json.dump(students, file, indent=4)


# CREATE
@app.post("/students")
def create_student(student: Student):

    students = load_students()

    student_id = str(student.id)

    if student_id in students:
        raise HTTPException(
            status_code=400,
            detail="Student already exists"
        )

    students[student_id] = student.model_dump()

    save_students(students)

    return {
        "message": "Student created successfully",
        "student": student
    }


# READ ALL
@app.get("/students")
def get_students():

    students = load_students()

    return list(students.values())


# READ ONE
@app.get("/students/{student_id}")
def get_student(student_id: int):

    students = load_students()

    student_id = str(student_id)

    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return students[student_id]


# UPDATE
@app.put("/students/{student_id}")
def update_student(
    student_id: int,
    student: Student
):

    students = load_students()

    student_id = str(student_id)

    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    students[student_id] = student.model_dump()

    save_students(students)

    return {
        "message": "Student updated successfully",
        "student": student
    }


# DELETE
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    students = load_students()

    student_id = str(student_id)

    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    del students[student_id]

    save_students(students)

    return {
        "message": "Student deleted successfully"
    }