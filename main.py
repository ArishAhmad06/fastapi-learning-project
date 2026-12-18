from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field, EmailStr

app = FastAPI()


students = [
    {"std_id":1, "name":"sana", "age":22, "enrollment_no":"LNC123","email":"sana123@gmail.com", "password":"1234" },
]

class Student(BaseModel):
    name:str = Field(min_length=3, max_length=30)
    age:int = Field (gt=0,le=100)
    enrollment_no:str
    email: EmailStr
    password: str

class StudentCreate(BaseModel):
    name:str
    age:int
    enrollment_no:str
    email: EmailStr
    password:str

class StudentResponse(BaseModel):
     std_id:int
     name:str
     age:int
     enrollment_no:str
     email: EmailStr

class StudentCreateResponse(BaseModel):
     message:str
     Student:StudentResponse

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
@app.get("/students", response_model=list[StudentResponse], status_code=status.HTTP_200_OK)
def get_students():
    try:
        return students
    
    except Exception:
            raise HTTPException(
                status_code = 500,
                detail = "Something went wrong"
            )




# get student by Id
@app.get("/students/{id}" ,response_model=StudentResponse)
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
@app.post("/students/create", response_model=StudentCreateResponse)
def create_students(student: StudentCreate):

    try:

        new_id = max((s["std_id"] for s in students), default=0)+1

        new_student = {
                "std_id":new_id,
                "name":student.name,
                "age": student.age,
                "enrollment_no":student.enrollment_no,
                "email":student.email,
                "password":student.password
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
                    exist_std["enrollment_no"] =  student.enrollment_no
                    exist_std["email"] =  student.email
                    exist_std["password"] =  student.password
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
## responce_model = provide response structure data