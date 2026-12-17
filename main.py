from fastapi import FastAPI
from routers.jobs import jobs_router
from routers.students import students_router
from routers.companies import companies_router
from database import Base
from database import engine

# creating my new server
app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(jobs_router)
app.include_router(companies_router)
app.include_router(students_router)


# testing the API
@app.get("/testing")
def testing():
    return {"message": "Welcome to Job Portal Server"}
