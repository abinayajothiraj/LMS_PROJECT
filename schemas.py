from pydantic import BaseModel


class UserCreate(BaseModel):
    name: str
    email: str

class CourseCreate(BaseModel):
    title: str
    description: str
    teacher_id: int

class EnrollmentCreate(BaseModel):
    student_id: int
    course_id: int

class LessonCreate(BaseModel):
    title: str
    content: str
    course_id: int