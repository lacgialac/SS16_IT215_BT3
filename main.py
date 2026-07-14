from fastapi import FastAPI
from database import Base, engine

from models.student import Student
from models.course import Course
from models.enrollment import Enrollment

app = FastAPI()

Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {"message": "Student Course Management API"}