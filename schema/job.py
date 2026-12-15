from pydantic import BaseModel, Field


class JobSchema(BaseModel):
    job_title: str = Field(..., min_length=4, max_length=12)

    location: str = Field(default="Chennai", min_length=2, max_length=30)

    salary: int | float = Field(...,gt=0,le=100)
