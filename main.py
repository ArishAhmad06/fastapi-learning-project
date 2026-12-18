from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, EmailStr

app = FastAPI()


students = [
    {"std_id":1, "name":"sana", "age":22, "email":"sana123@gmail.com"},
    {"std_id":2, "name":"fija", "age":21,  "email":"akhtarfija0987@gmail.com"},
    {"std_id":3, "name":"mahak", "age":20, "email":"mahak07@gmail.com"},
    {"std_id":4, "name":"tanishka", "age":21, "email":"tanishka@gmail.com"}
]

class Student(BaseModel):
    name:str = Field(min_length=3, max_length=30)
    age:int = Field (gt=0,le=100)
    email: EmailStr

## base endpoint
@app.get("/")
def home():
    try:
        return {"message": "Hello Team"}
    
    except Exception:
            raise HTTPException(
                status_code = 500,
                detail = "Something went wrong"
            )

## get students 
@app.get("/students")
def get_students():
    try:
        return students
    
    except Exception:
            raise HTTPException(
                status_code = 500,
                detail = "Something went wrong"
            )




# get student by Id
@app.get("/students/{id}")
def get_student(id: int):
    try:
        for student in students:
                if student["std_id"] == id:
                    return student
                
        raise HTTPException(
            status_code = 404,
            detail = "Student not found"
        )
    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code = 500,
            detail = "Something went wrong"
        )

## create new Student
@app.post("/students")
def create_students(student: Student):

    try:
        new_student = {
                "std_id":len(students) + 1,
                "name":student.name,
                "age": student.age
            }
        students.append(new_student)
        return {
                "message": "Student creted Successfully",
                "Student":new_student
            }
    except Exception:
        raise HTTPException(
                status_code = 500,
                detail = "Unable to create student"
            )


    
## update existing student
@app.put("/students/{id}")
def update_student(id:int, student: Student):
    try:
        for exist_std in students:
                if exist_std["std_id"] == id:
          
                    exist_std["name"] = student.name
                    exist_std["age"] =  student.age
                    return  {
                        "message": "student updated successfully",
                        "student":exist_std
                    }
        raise HTTPException(
                    status_code = 404,
                    detail = "Student not found"
                )
    except HTTPException:
        raise    

    except Exception:
            raise HTTPException(
                    status_code = 500,
                    detail = "Unable to update student"
                )
        



## delete student
@app.delete("/students/{id}")
def delete_student(id:int):
    try:
        for student in students:
                if student["std_id"] == id:
                    students.remove(student)
                     
                    return  {
                        "message": "student deleted successfully",
                    }
        raise HTTPException(
            status_code = 404,
            detail = "Student not found"
                    )
    except HTTPException:
                    raise
    except Exception:
        raise HTTPException(
             status_code = 500,
             detail = "Unable to update student"
                )

## fastapi instasllation and setup
## get - get endpint
## post - create student
## put - update by id
## get - student by id 
## delete - delete by id 
## pydantic basemodel
## HTTPException(404,500)
# try-except

## next topic = advanced pydantic validation 
## emailstr - Email validation
## responce_model = 