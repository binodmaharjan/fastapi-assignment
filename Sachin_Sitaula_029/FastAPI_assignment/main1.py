
from fastapi import FastAPI, HTTPException
import json
import os
from pydantic import BaseModel

class StudentCreate(BaseModel):
    name: str
    email: str
    age: int
    faculty: str
    marks: float


class StudentUpdate(BaseModel):
    name: str | None = None
    email: str | None = None
    age: int | None = None
    faculty: str | None = None
    marks: float | None = None



app = FastAPI(title="Student Management API")

# JSON file to store student records
FILE_NAME = "students.json"


# Create JSON file with sample data if it doesn't exist
if not os.path.exists(FILE_NAME):
    sample_students = [
        {
            "id": 1,
            "name": "Ram",
            "email": "ram@gmail.com",
            "age": 21,
            "faculty": "Computer Engineering",
            "marks": 85
        },
        {
            "id": 2,
            "name": "Sita",
            "email": "sita@gmail.com",
            "age": 22,
            "faculty": "Information Technology",
            "marks": 90
        },
        {
            "id": 3,
            "name": "Hari",
            "email": "hari@gmail.com",
            "age": 20,
            "faculty": "Computer Engineering",
            "marks": 75
        }
    ]

    with open(FILE_NAME, "w") as file:
        json.dump(sample_students, file, indent=4)


# Function to read students from JSON file
def load_students():
    with open(FILE_NAME, "r") as file:
        return json.load(file)


# Function to save students into JSON file
def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)



# TASK 1: Retrieve All Students


@app.get("/students")
async def get_all_students():
    students = load_students()
    return students


# ADDITIONAL TASK 3: Find Toppers (Marks > 80)

@app.get("/students/topper")
async def get_toppers():
    students = load_students()

    toppers = [
        student for student in students
        if student["marks"] > 80
    ]

    return toppers



# ADDITIONAL TASK 4: Calculate Average Marks


@app.get("/students/average")
async def calculate_average():
    students = load_students()

    if not students:
        return {
            "total_students": 0,
            "average_marks": 0
        }

    total = sum(student["marks"] for student in students)

    average = total / len(students)

    return {
        "total_students": len(students),
        "average_marks": round(average, 2)
    }




# TASK 2: Retrieve Student by ID


@app.get("/students/{student_id}")
async def get_student(student_id: int):
    students = load_students()

    for student in students:
        if student["id"] == student_id:
            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )



# TASK 3: Add a New Student


@app.post("/students", status_code=201)
async def add_student(new_student: StudentCreate):
    students = load_students()

    if students:
        new_id = max(student["id"] for student in students) + 1
    else:
        new_id = 1

    student = {
        "id": new_id,
        **new_student.model_dump()
    }

    students.append(student)
    save_students(students)

    return {
        "message": "Student added successfully",
        "student": student
    }



# TASK 4: Update Student Information


@app.put("/students/{student_id}")
async def update_student(student_id: int, updated_data: StudentUpdate):

    students = load_students()

    for student in students:
        if student["id"] == student_id:

            changes = updated_data.model_dump(exclude_unset=True)

            student.update(changes)

            save_students(students)

            return {
                "message": "Student updated successfully",
                "student": student
            }

    raise HTTPException(status_code=404, detail="Student not found")



# TASK 5: Delete a Student


@app.delete("/students/{student_id}")
async def delete_student(student_id: int):
    students = load_students()

    for student in students:
        if student["id"] == student_id:

            students.remove(student)

            save_students(students)

            return {
                "message": "Student deleted successfully",
                "student_id": student_id
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )



# ADDITIONAL TASK 1: Search Student by Name

@app.get("/students/search/{name}")
async def search_student(name: str):
    students = load_students()

    result = [
        student for student in students
        if name.lower() in student["name"].lower()
    ]

    return result


# ADDITIONAL TASK 2: Filter Students by Faculty


@app.get("/students/faculty/{faculty_name}")
async def filter_by_faculty(faculty_name: str):
    students = load_students()

    result = [
        student for student in students
        if student["faculty"].lower() == faculty_name.lower()
    ]

    return result


