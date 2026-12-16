from fastapi import APIRouter

students_router = APIRouter(prefix="/students", tags=["students"])


@students_router.get("/")
def get_all_students():
    return {"message": "this has all students"}
