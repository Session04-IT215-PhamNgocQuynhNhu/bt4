from fastapi import FastAPI, HTTPException, Status
from pydantic import BaseModel, Field, EmailStr
from typing import Optional

app = FastAPI(title="Hệ thống Đăng ký Học viên - Rikkei Education")

db_students = [
    {
        "full_name": "Tran Van B",
        "email": "existing@gmail.com",
        "age": 22,
        "course": "python",
        "phone": "0123456789"
    }
]


class StudentCreate(BaseModel):
    full_name: str = Field(..., min_length=3, description="Họ tên học viên không được để trống và từ 3 ký tự trở lên")
    

    email: EmailStr = Field(..., description="Email học viên bắt buộc và đúng định dạng")
    
    age: Optional[int] = Field(None, ge=0, description="Tuổi học viên (nếu có) phải lớn hơn hoặc bằng 0")
    course: Optional[str] = None
    phone: Optional[str] = None


@app.post("/students", status_code=201)
def register_student(student_data: StudentCreate):
    for student in db_students:
        if student["email"] == student_data.email:
            raise HTTPException(
                status_code=400, 
                detail="Email đã tồn tại trong hệ thống"
            )
            
    new_student = student_data.model_dump()
    db_students.append(new_student)
    
    return {
        "message": "Đăng ký học viên mới thành công!",
        "student": new_student
    }