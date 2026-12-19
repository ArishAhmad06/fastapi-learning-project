from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field, EmailStr
from typing import Optional

app = FastAPI()

# In-memory storage (for demo; in production use DB)
students = [
    {"std_id": 1, "name": "sana", "age": 22, "enrollment_no": "LNC123", "email": "sana123@gmail.com", "password": "1234"},
]

# Pydantic models
class Student(BaseModel):
    name: str = Field(min_length=3, max_length=30)
    age: int = Field(gt=0, le=100)
    enrollment_no: str
    email: EmailStr
    password: str

class StudentCreate(BaseModel):
    name: str = Field(min_length=3, max_length=30)
    age: int = Field(gt=0, le=100)
    enrollment_no: str
    email: EmailStr
    password: str

class StudentResponse(BaseModel):
    std_id: int
    name: str
    age: int
    enrollment_no: str
    email: EmailStr

class StudentCreateResponse(BaseModel):
    message: str
    student: StudentResponse

def handle_exception(exc: Exception):
    raise HTTPException(
        status_code=500,
        detail="Something went wrong",
    )

@app.get("/", response_model=dict)
def home():
        return {"message": "Hello Team"}


@app.get("/students", response_model=list[StudentResponse], status_code=status.HTTP_200_OK)
def get_students():
    try:
        return students
    except Exception as e:
        handle_exception(e)

# get student by name
@app.get("/students/search")
def search_student(name: str):
    result = [
        student for student in students
        if name.lower() in student["name"].lower()
    ]
    return {
        "search": name,
        "students": result,
    }

# get student by Id
@app.get("/students/{id}", response_model=StudentResponse)
def get_student(id: int):
    try:
        for student in students:
            if student["std_id"] == id:
                return student
        raise HTTPException(
            status_code=404,
            detail="Student not found",
        )
    except HTTPException:
        raise
    except Exception as e:
        handle_exception(e)


# get student by age
@app.get("/students")
def get_students_by_age(age:Optional[int]= None):

    if age is None:
         return {
            "message": "Please provide age"
         }
    result = [
        student for student in students 
        if student["age"] == age
        ]

    return {
        "age" :age,
        "total_students":len(result),
        "students":result
    }


@app.post("/students/create", response_model=StudentCreateResponse)
def create_students(student: StudentCreate):
    try:
        new_id = max((s["std_id"] for s in students), default=0) + 1

        new_student = {
            "std_id": new_id,
            "name": student.name,
            "age": student.age,
            "enrollment_no": student.enrollment_no,
            "email": student.email,
            "password": student.password,
        }
        students.append(new_student)
        return {
            "message": "Student created Successfully",
            "student": new_student,
        }
    except Exception as e:
        handle_exception(e)

@app.put("/students/{id}", response_model=StudentCreateResponse)
def update_student(id: int, student: Student):
    try:
        for exist_std in students:
            if exist_std["std_id"] == id:
                exist_std.update(
                    name=student.name,
                    age=student.age,
                    enrollment_no=student.enrollment_no,
                    email=student.email,
                    password=student.password,
                )
                return {
                    "message": "student updated successfully",
                    "student": exist_std,
                }
        raise HTTPException(
            status_code=404,
            detail="Student not found",
        )
    except HTTPException:
        raise
    except Exception as e:
        handle_exception(e)

@app.delete("/students/{id}")
def delete_student(id: int):
    try:
        for i, student in enumerate(students):
            if student["std_id"] == id:
                students.pop(i)
                return {
                    "message": "student deleted successfully",
                }
        raise HTTPException(
            status_code=404,
            detail="Student not found",
        )
    except HTTPException:
        raise
    except Exception as e:
        handle_exception(e)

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
## Query parameter = ? = query parameter ki beginning

# Get == /students?arish+ahmad&age=21
# path -- /students/5
## query -- /students?age=5