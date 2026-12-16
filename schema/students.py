from pydantic import BaseModel


class StudentSchema(BaseModel):
    student_name: str
    email: str
    phone: str
