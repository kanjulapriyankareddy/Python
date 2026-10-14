from fastapi import FastAPI,HTTPException

from pydantic import BaseModel # pydantic Useful for APIs and data validation


app =FastAPI(
    Title="FastAPI Application",
    description=" This is a sample FastAPI Application",
    Version="1.0.0"
)

class Student(BaseModel):
    name:str
    age:int
    email:str
    course:str

# temporary data storage for students

students={
     1: {"name":"jhon doe",
         "age" : 22,
         "email":"john.deo@gmail.com",
         "course":"computer science"
         },
     2: 
        {
          "name":"Jane Smith",
          "age": 30,
          "email":"Jane.smith@gmail.com",
          "course":"AI&ML"

        } ,
 }   

@app.get("/")
def welcome():
     return "Welcome to the AI&ML COURSE "

@app.get("/intro")
def intro():
     return "creating the path"

@app.get("/main")
def main():
    return "this ia main application of FastAPI"

@app.get("/main/main/bhavana")
def test():
   return  "this is a test line"    

 # getting all the students
@app.get("/students")
def all_students():
    return students

# getting single student details
@app.get("/students/{student_id}")
def get_student(student_id:int):
    if student_id not in students:
        raise HTTPException(status_code=404,detail="student not found")
    else:
        return students[student_id]

# post method used to create new record
 # post create student
@app.post("/students")
def add_student(student:Student):
    new_id=max(students.keys(),default=0)+1
    students[new_id]=student.model_dump()
    return {
        "message" :"student created",
        "student_id":new_id,
        "student_data": student.model_dump()

    }
#put update entire student that already existed
@app.put("/students/{student_id}")
def update_student(student_id,student:Student):
 if student_id not in students:
        raise HTTPException(status_code=404,detail="student not found")
 students[student_id]=student.model_dump()
 return {
            "message":"updated succesfully",
            "student_id" :student_id,
            "student_data":student.model_dump()
        }
        
# delete
@app.delete("/students/{student_id}")
def del_student(student_id:int):
    if student_id not in students:
        raise HTTPException(satuts_code=404,detail="student not found")
    del students[student_id]
    return {"message":"delted",
            "student_data":students[student_id]
            }