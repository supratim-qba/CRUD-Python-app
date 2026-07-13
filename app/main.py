from fastapi import FastAPI, HTTPException, status
from typing import List
from app.models import create_table
from app.crud import get_all_students, get_student_by_id, update_student
from app.schemas import StudentResponse, StudentUpdateRequest



app = FastAPI(
    title="Student CRUD API",
    description="FastAPI layer over psycopg2 + PostgreSQL student database",
    version="1.0.0",
)


 
@app.on_event("startup")
def on_startup():
    """
    Runs once when the server starts.
    Calls your existing create_table() from models.py —
    creates the students table only if it doesn't already exist (IF NOT EXISTS).
    Safe to run every time.
    """
    create_table()

@app.get("/", tags=["Health"])
def root():
    """Quick sanity check that the server is up."""
    return {"status": "ok", "message": "Student CRUD API is running"}

@app.get(
    "/students",
    response_model=List[StudentResponse],  # tells FastAPI: return a LIST of StudentResponse
    status_code=status.HTTP_200_OK,
    tags=["Students"],
    summary="Get all students",
)
def read_all_students():
    """
    Calls crud.get_all_students() which runs SELECT * FROM students.
    Returns a list of StudentResponse objects.

    Flow:
      Request → FastAPI → get_all_students() → raw tuple rows
      → [StudentResponse.from_row(row) for row in rows] → JSON response
    """
    rows = get_all_students()  # returns list of tuples from psycopg2

    if not rows:
        return []

    return [StudentResponse.from_row(row) for row in rows]


@app.get(
    "/students/{student_id}",
    response_model=StudentResponse,  
    status_code=status.HTTP_200_OK,
    tags=["Students"],
    summary="Get a student by ID",
)
def read_student(student_id: int):
    """
    Calls crud.get_student_by_id(student_id).
    Raises 404 if the student doesn't exist in the DB.

    Path parameter:
      student_id (int) — the auto-increment primary key from the students table

    Flow:
      GET /students/3 → student_id=3 → get_student_by_id(3)
      → tuple row or None → StudentResponse.from_row(row) or 404
    """
    row = get_student_by_id(student_id)  # returns a single tuple or None

    if row is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Student with id={student_id} not found",
        )

    return StudentResponse.from_row(row)


@app.patch(
    "/students/{student_id}",
    response_model=StudentResponse,   # returns the updated student
    status_code=status.HTTP_200_OK,
    tags=["Students"],
    summary="Partially update a student",
)
def patch_student(student_id: int, payload: StudentUpdateRequest):
    """
    Partially updates a student — only the fields you send in the request body
    are changed; everything else stays untouched.

    Why PATCH and not PUT?
      PUT = replace the entire resource (all fields required)
      PATCH = update only what you send (all fields optional) ← our case

    Request body example (only send what you want to change):
      { "department": "Mechanical", "year": 4 }

    Flow:
      1. Check the student exists → 404 if not
      2. Call crud.update_student() with only the non-None fields
         (your existing update_student already skips None values)
      3. Re-fetch the updated row and return it
    """
    existing = get_student_by_id(student_id)
    if existing is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Student with id={student_id} not found",
        )

    update_student(
        student_id=student_id,
        new_name=payload.name,           
        new_email=payload.email,         
        new_department=payload.department,
        new_year=payload.year,
    )
    updated_row = get_student_by_id(student_id)
    return StudentResponse.from_row(updated_row)