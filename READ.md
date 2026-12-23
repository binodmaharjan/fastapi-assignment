# Assignment: Develop a REST API Using FastAPI and JSON

**Subject:** Python Programming / Data Science  
**Topic:** REST API Development  
**Technology:** Python, FastAPI, JSON  
**Database:** Not required  
**Pydantic:** optional (user for data validation and more)

## 1. Objective

Develop a Student Management REST API using FastAPI. The application must store and manage student records using a local JSON file instead of a traditional database.

Students must implement CRUD (Create, Read, Update, Delete) operations.

## 2. Student Data Structure

Create a file named `students.json` and store the following sample records:

```json
[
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
```

## 3. Requirements

Implement the following API endpoints:

### Task 1: Retrieve All Students

- HTTP Method: GET
- Endpoint: `/students`
- Return all student records from `students.json`.

### Task 2: Retrieve Student by ID

- HTTP Method: GET
- Endpoint: `/students/{student_id}`
- Return the student matching the given ID.
- If the student does not exist, return HTTP 404.

### Task 3: Add a New Student

- HTTP Method: POST
- Endpoint: `/students`

Accept the following JSON:

```json
{
    "name": "Anita",
    "email": "anita@gmail.com",
    "age": 23,
    "faculty": "Computer Engineering",
    "marks": 88
}
```

Requirements:
- Generate a unique student ID automatically.
- Add the student to the existing list.
- Save the updated records in `students.json`.

### Task 4: Update Student Information

- HTTP Method: PUT
- Endpoint: `/students/{student_id}`

Requirements:
- Update the student's information.
- Save the updated data in the JSON file.
- Return HTTP 404 if the student does not exist.

### Task 5: Delete a Student

- HTTP Method: DELETE
- Endpoint: `/students/{student_id}`

Requirements:
- Delete the student matching the given ID.
- Save the updated records in the JSON file.
- Return an appropriate success or error message.

## 4. Additional Tasks

Implement the following features:

1. **Search by Name:** Create `/students/search/{name}` to find students by name.
2. **Filter by Faculty:** Create `/students/faculty/{faculty_name}` to retrieve students from a particular faculty.
3. **Filter by Marks:** Create `/students/topper` to return students who scored more than 80 marks.
4. **Calculate Average:** Create `/students/average` to calculate the average marks of all students.

## 5. Technical Requirements

- Use FastAPI and Uvicorn.
- Use Python's built-in `json` module.
- Use Python lists and dictionaries to manage student records.
- Use `json.load()` to read data.
- Use `json.dump()` to write data.
- Use `await request.json()` to receive JSON request bodies.
- Use HTTPException to handle errors.
- Do not use SQLite, MySQL, MongoDB, or any other database.

## 6. Testing

Test all endpoints using FastAPI Swagger documentation:

`http://127.0.0.1:8000/docs`

Test the following:
- Retrieve all students.
- Retrieve an existing and a non-existing student.
- Add a new student.
- Update an existing student.
- Delete a student.
- Verify that changes are reflected in `students.json`.


## Getting Started

Follow these steps before starting the assignment.

### Step 1: Create Your Own Repository

1. Open the teacher's GitHub assignment repository.
2. Click **Use this template**.
3. Select **Create a new repository**.
4. Enter your repository name (e.g., `fastapi-assignment`-{yourname}).
5. Select your GitHub account as the owner.
6. Click **Create repository**.

You now have your own copy of the assignment repository. Complete all your work in this repository.

### Step 2: Clone Your Repository

Open your terminal and execute:

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY_NAME.git
```

Navigate into the project directory:

```bash
cd YOUR_REPOSITORY_NAME
```

### Step 3: Create a Virtual Environment (Recommended)

Create a Python virtual environment:

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 4: Install Requirements

Install all required Python packages from `requirements.txt`:

```bash
pip install -r requirements.txt
```

This installs FastAPI, Uvicorn and other required dependencies.

### Step 5: Run the FastAPI Server

Execute the following command:

```bash
uvicorn main:app --reload
```

**Explanation:**

- `uvicorn`: Runs the FastAPI application.
- `main`: Refers to the `main.py` Python file.
- `app`: Refers to the FastAPI application instance (`app = FastAPI()`).
- `--reload`: Automatically restarts the server whenever you modify your Python code.

If the server starts successfully, you should see:

```text
Uvicorn running on http://127.0.0.1:8000
```

### Step 6: Open API Documentation

Open the following URL in your browser:

[**http://127.0.0.1:8000/docs**](http://127.0.0.1:8000/docs)

You will see the interactive Swagger UI documentation, where you can test your API endpoints.

### Step 7: Start Working on the Assignment

Implement all the required API endpoints described below.

After completing your assignment, commit and push your code to your GitHub repository:

```bash
git add .
git commit -m "Complete FastAPI REST API assignment"
git push origin main
```

**Submission:** Submit your GitHub repository URL to your instructor.

---

## Assignment Requirements

[Continue with the CRUD operations, additional tasks, technical requirements, testing and evaluation criteria below.]
