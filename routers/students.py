from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session
from models.students import Students
from schema.students import StudentSchema

from database import connect_to_db

students_router = APIRouter(prefix="/students")


@students_router.get("/")
def get_all_students(db: Session = Depends(connect_to_db)):
    answer = db.query(Students).all()
    return answer


@students_router.get("/{id}")
def get_student_by_id(id, db: Session = Depends(connect_to_db)):
    pass


# create a new student
@students_router.post("/")
def create_student(new_data: StudentSchema, db: Session = Depends(connect_to_db)):
    answer = Students(
        student_name=new_data.student_name, phone=new_data.phone, email=new_data.email
    )
    # I am adding the Students Object into my db
    db.add(answer)

    # I am committing my entry before I close
    db.commit()

    db.refresh()
    return {"message": "new student added successfully"}
