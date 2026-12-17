from pydantic import BaseModel


class StudentSchema(BaseModel):
    student_name: str
    phone: str
    email: str
