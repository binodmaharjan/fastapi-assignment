
from fastapi import FastAPI, HTTPException, Request
import json

app = FastAPI()

FILE = "students.json"


# Read users from JSON file
def read_students():
    with open(FILE, "r") as f:
        return json.load(f)



# GET: Retrieve all students
@app.get("/students")
def get_users():
    users = read_students()
    return users 


# TODO 2: Write students into JSON

# TODO 3: GET all students

# TODO 4: GET student by ID

# TODO 5: POST new student

# TODO 6: PUT update student

# TODO 7: DELETE student



