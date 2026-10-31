from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
app=FastAPI()
class Student(BaseModel):
    name:str
    age:int
    email:str
    course:str
    student_id:int

students1={
    1:{"name" : "bhavana",
       "age" : 34,
       "email" :"bha@gmail.com",
       "course":"c++"},

    2:{"name":"priyanka",
       "age":45,
       "email":"xyz@gmail.com",
       "course":"c"},   
}
@app.get("/students1")
def students():
    return students1

@app.get("/students1/{student_id:int}")
def get_student(student_id):
    if student_id not in students1:
     raise HTTPException(status_code=404,detail="student not found")
    else:
     return students1[student_id]

@app.post("/students1")  
def add_student(student:Student):
   new_id=max(students1.keys(),default=0)+1
   student_data=student.model_dump()
   students1[new_id]=student_data
   return  {
      "message" :"student created succesfully",
            "student_id" : new_id,
            "student_data" :student.model_dump()
   }

