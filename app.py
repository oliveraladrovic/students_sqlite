from fastapi import FastAPI, Depends, HTTPException
from database import engine, get_db
from models import Base, Student
from pydantic import BaseModel
from typing import List
from sqlalchemy.orm import Session

app = FastAPI()

Base.metadata.create_all(bind=engine)

class StudentIn(BaseModel):
    first_name: str
    last_name: str
    average: float

class StudentOut(BaseModel):
    id: int
    first_name: str
    last_name: str
    average: float
    passed: bool

def find_student(student_id: int, db: Session) -> Student:
    student = db.query(Student).filter(Student.id == student_id).first()
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found.")
    return student


@app.post("/students", response_model=StudentOut)
def create_student(student_in: StudentIn, db: Session = Depends(get_db)):
    student = Student(
        first_name = student_in.first_name,
        last_name = student_in.last_name,
        average = student_in.average,
        passed = student_in.average >= 1.5
    )
    db.add(student)
    db.commit()
    db.refresh(student)
    return student

@app.get("/students", response_model=List[StudentOut])
def get_students(db: Session = Depends(get_db)):
    return db.query(Student).all()

@app.get("/students/{student_id}", response_model=StudentOut)
def get_student_by_id(student_id: int, db: Session = Depends(get_db)):
    return find_student(student_id, db)

@app.put("/students/{student_id}", response_model=StudentOut)
def update_student(student_id: int, student_in: StudentIn, db: Session = Depends(get_db)):
    student = find_student(student_id, db)
    student.first_name = student_in.first_name
    student.last_name = student_in.last_name
    student.average = student_in.average
    student.passed = student_in.average >= 1.5
    db.commit()
    db.refresh(student)
    return student

@app.delete("/students/{student_id}", response_model=StudentOut)
def delete_student(student_id: int, db: Session = Depends(get_db)):
    student = find_student(student_id, db)
    db.delete(student)
    db.commit()
    return student