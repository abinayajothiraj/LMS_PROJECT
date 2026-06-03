from fastapi import FastAPI
from database import engine
from models import Base
from sqlalchemy.orm import Session
from fastapi import Depends
from database import SessionLocal
from schemas import UserCreate
from crud import create_user
from schemas import CourseCreate
from crud import create_course
from schemas import EnrollmentCreate
from crud import enroll_student
from schemas import LessonCreate
from crud import create_lesson
from crud import get_lessons, get_enrollments
from crud import get_users, get_courses
from crud import update_course, delete_course






Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


@app.get("/")

def home():
    return {"message": "LMS API Running"}

#users
@app.post("/users", tags=["Users"])
def add_user(
        user: UserCreate,
        db: Session = Depends(get_db)
):
    return create_user(db, user)

@app.get("/users",tags=["Users"])
def view_users(
    db: Session = Depends(get_db)
):
    return get_users(db)

#courses
@app.post("/courses", tags=["Courses"])
def add_course(
    course: CourseCreate,
    db: Session = Depends(get_db)
):
    return create_course(db, course)

@app.get("/courses", tags=["Courses"])
def view_courses(
    db: Session = Depends(get_db)
):
    return get_courses(db)

#enroll
@app.post("/enroll", tags=["Enrollments"])
def enroll(
    enrollment: EnrollmentCreate,
    db: Session = Depends(get_db)
):
    return enroll_student(db, enrollment)

@app.get("/enrollments", tags=["Enrollments"])
def view_enrollments(
    db: Session = Depends(get_db)
):
    return get_enrollments(db)

#lessons
@app.post("/lessons", tags=["Lessons"])
def add_lesson(
    lesson: LessonCreate,
    db: Session = Depends(get_db)
):
    return create_lesson(db, lesson)

@app.get("/lessons", tags=["Lessons"])
def view_lessons(
    db: Session = Depends(get_db)
):
    return get_lessons(db)

@app.put("/courses/{course_id}")
def edit_course(
    course_id: int,
    course: CourseCreate,
    db: Session = Depends(get_db)
):
    return update_course(
        db,
        course_id,
        course
    )

@app.delete("/courses/{course_id}")
def remove_course(
    course_id: int,
    db: Session = Depends(get_db)
):
    return delete_course(
        db,
        course_id
    )