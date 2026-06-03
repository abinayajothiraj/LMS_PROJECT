from models import User
from models import Course
from models import Enrollment
from models import Lesson

def create_user(db, user):

    new_user = User(
        name=user.name,
        email=user.email
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

def create_course(db, course):

    new_course = Course(
        title=course.title,
        description=course.description,
        teacher_id=course.teacher_id
    )

    db.add(new_course)

    db.commit()

    db.refresh(new_course)

    return new_course

def enroll_student(db, enrollment):

    new_enrollment = Enrollment(
        student_id=enrollment.student_id,
        course_id=enrollment.course_id
    )

    db.add(new_enrollment)

    db.commit()

    db.refresh(new_enrollment)

    return new_enrollment

def create_lesson(db, lesson):

    new_lesson = Lesson(
        title=lesson.title,
        content=lesson.content,
        course_id=lesson.course_id
    )

    db.add(new_lesson)

    db.commit()

    db.refresh(new_lesson)

    return new_lesson

def get_users(db):
    return db.query(User).all()

def get_courses(db):
    return db.query(Course).all()

def get_enrollments(db):
    return db.query(Enrollment).all()

def get_lessons(db):
    return db.query(Lesson).all()

#Update Course
def update_course(db, course_id, course_data):

    course = db.query(Course).filter(
        Course.id == course_id
    ).first()

    if not course:
        return None

    course.title = course_data.title
    course.description = course_data.description
    course.teacher_id = course_data.teacher_id

    db.commit()
    db.refresh(course)

    return course

#Delete course
def delete_course(db, course_id):

    course = db.query(Course).filter(
        Course.id == course_id
    ).first()

    if not course:
        return None

    db.delete(course)
    db.commit()

    return {"message": "Course deleted successfully"}
