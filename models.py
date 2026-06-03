from sqlalchemy import Column, Integer, String, ForeignKey
from database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    email = Column(String(100), unique=True)


class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True)

    title = Column(String(100))

    description = Column(String(300))

    teacher_id = Column(
        Integer,
        ForeignKey("users.id")
    )

class Enrollment(Base):
    __tablename__ = "enrollments"

    id = Column(Integer, primary_key=True)

    student_id = Column(
        Integer,
        ForeignKey("users.id")
    )

    course_id = Column(
        Integer,
        ForeignKey("courses.id")
    )

class Lesson(Base):
    __tablename__ = "lessons"

    id = Column(Integer, primary_key=True)

    title = Column(String(100))

    content = Column(String(500))

    course_id = Column(
        Integer,
        ForeignKey("courses.id")
    )