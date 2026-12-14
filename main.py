from fastapi import FastAPI
from schema.job import JobSchema

# creating my new server
app = FastAPI()


# testing the API
@app.get("/testing")
def testing():
    return {"message": "Welcome to Job Portal Server"}


job_lists = [
    {
        "id": 1,
        "job_title": "Python Backend Developer",
        "location": "Chennai",
        "salary": 7.5,
    },
    {
        "id": 2,
        "job_title": "Frontend React Developer",
        "location": "Bengaluru",
        "salary": 8.0,
    },
    {
        "id": 3,
        "job_title": "Full Stack Developer",
        "location": "Chennai",
        "salary": 9.2,
    },
    {"id": 4, "job_title": "Data Analyst", "location": "Hyderabad", "salary": 6.5},
    {
        "id": 5,
        "job_title": "Junior FastAPI Developer",
        "location": "Coimbatore",
        "salary": 4.8,
    },
    {
        "id": 6,
        "job_title": "Software Engineer",
        "location": "Bengaluru",
        "salary": 10.5,
    },
    {"id": 7, "job_title": "QA Automation Engineer", "location": "Pune", "salary": 5.5},
    {"id": 8, "job_title": "DevOps Engineer", "location": "Chennai", "salary": 11.0},
    {"id": 9, "job_title": "UI/UX Designer", "location": "Hyderabad", "salary": 6.0},
    {
        "id": 10,
        "job_title": "Associate Python Developer",
        "location": "Bengaluru",
        "salary": 5.2,
    },
]


# get ALL the jobs lists
@app.get("/jobs")
def get_all_jobs(
    location: str | None = None, job_title: str | None = None
):  # default parameters
    print(location)
    if location == None:
        return job_lists
    else:
        output = []
        for job in job_lists:
            a = job["location"]
            b = job["job_title"]
            if a == location and b == job_title:
                output.append(job)
        return output


# get the job by Id
@app.get("/jobs/{id}")
def get_job_by_id(id):
    for job in job_lists:
        a = job["id"]
        if a == int(id):
            return job
    return {"message": "no job is found"}


# Create a new Job Role
@app.post("/jobs")
def create_job(job_role: JobSchema):  # request body
    print(job_role)

    new_job = {
        "id": len(job_lists) + 1,
        "job_title": job_role.job_title,
        "location": job_role.location,
        "salary": job_role.salary,
    }

    job_lists.append(new_job)

    return {"message": "New Job Role Created Successfully"}
