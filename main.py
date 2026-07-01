from fastapi import FastAPI, status, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

students = [
    {"id": 1, "code": "SV001", "name": "Nguyen Van A", "email": "a@gmail.com", "age": 20},
    {"id": 2, "code": "SV002", "name": "Tran Thi B", "email": "b@gmail.com", "age": 22},
    {"id": 3, "code": "SV003", "name": "Le Van C", "email": "c@gmail.com", "age": 18}
]

class StudentSchema(BaseModel):
    code: str
    name: str = Field(..., min_length=1)
    email: str = Field(..., min_length=1)
    age: int = Field(..., gt=0)

@app.post("/students", tags=["Students"], summary="Thêm học viên", status_code=status.HTTP_201_CREATED)
def create_new_student(student_schema: StudentSchema):
    id = len(students) + 1

    for stu in students:
        if stu.get("code").lower() == student_schema.code.lower():
            raise HTTPException(
                status_code=409,
                detail="Mã code đã tồn tại"
            )

    new_stu = {
        "id": id,
        "code": student_schema.code,
        "name": student_schema.name,
        "email": student_schema.email,
        "age": student_schema.age
    }

    students.append(new_stu)
    return {
        "status_code": 201,
        "message": "Thêm học viên thành công",
        "data": new_stu
    }

# @app.get("/students", tags=["Students"], summary="Lấy danh sách học viên")
# def get_all_students():
#     return {
#         "status_code": 200,
#         "message": "Lấy danh sách học viên thành công",
#         "data": students
#     }

@app.get("/students/{student_id}", tags=["Students"], summary="Lấy chi tiết học viên")
def get_student_by_id(student_id: int):
    for stu in students:
        if stu.get("id") == student_id:
            return {
                "status_code": 200,
                "message": "Lấy chi tiết học viên thành công",
                "data": stu
            }
    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )

@app.put("/students/{student_id}", tags=["Students"], summary="Cập nhật học viên theo id")
def update_student_by_id(student_id: int, student_schema: StudentSchema):
    for stu in students:
        if stu.get("id") == student_id:
            stu["code"] = student_schema.code
            stu["name"] = student_schema.name
            stu["email"] = student_schema.email
            stu["age"] = student_schema.age
            return {
                "status_code": 200,
                "message": "Cập nhật học viên thành công",
                "data": stu
            }
    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )

@app.delete("/students/{student_id}", tags=["Students"], summary="Xóa học viên theo id")
def delete_stu_by_id(student_id: int):
    for stu in students:
        if stu.get("id") == student_id:
            students.remove(stu)
            return {
                "status_code": 200,
                "message": "Xóa học viên thành công",
                "data": stu
            }
    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )

@app.get("/students", tags=["Students"], summary="Tìm kiếm và lọc học viên")
def find_students(
    keyword: str = None,
    min_age: int = None,
    max_age: int = None
):
    find_stu_list = []
    for stu in students:
        if keyword is not None:
            if keyword.lower() not in stu.get("name").lower() and keyword.lower() not in stu.get("code").lower() and keyword.lower() not in stu.get("email").lower():
                continue
        if min_age is not None:
            if stu["age"] < min_age:
                continue
        if max_age is not None:
            if stu["age"] > max_age:
                continue
        find_stu_list.append(stu)
    return {
        "status_code": 200,
        "message": "Tìm học viên thành công",
        "data": find_stu_list
    }