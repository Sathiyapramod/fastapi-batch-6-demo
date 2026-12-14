from pydantic import BaseModel 

class JobSchema(BaseModel):
    job_title: str
    location: str
    salary: int | float