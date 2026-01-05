from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3
print(sqlite3.sqlite_version)


app=FastAPI()
DATABASE_URL = "sqlite:///./students.db"

students_database=[]
class Student_class(BaseModel):
    id:int
    name:str
    percentage:float

@app.post("/students_database")
def add_student(student:Student_class):
    students_database.append(student)
    return{"New student is added"}

@app.get("/students_database")
def get_student():
    return students_database

@app.put("/students_database/{student_id}")
def update_student(student_id:int,updated_student:Student_class):
    for i,student in enumerate(students_database):
        if student.id==student_id:
            students_database[i]=updated_student
            return {"Student is updated"}
    return {"You are getting error"}

@app.delete("/students_database/{student_id}")
def delete_student(student_id:int):
    for student in students_database:
        if student.id==student_id:
            students_database.remove(student)
            return {"Student is deleted"}
    return {"You are getting error"}
