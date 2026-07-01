from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

class Course(BaseModel):
    code: str
    name: str
    duration: int
    fee: int

@app.post("/courses")
def add_course(course: Course):
    for c in courses:
        if c["code"] == course.code:
            return {"message": "Code đã tồn tại"}

    if course.name == "":
        return {"message": "Name không được rỗng"}

    if course.duration <= 0:
        return {"message": "Duration phải lớn hơn 0"}

    if course.fee < 0:
        return {"message": "Fee phải lớn hơn hoặc bằng 0"}

    new_course = {
        "id": len(courses) + 1,
        "code": course.code,
        "name": course.name,
        "duration": course.duration,
        "fee": course.fee
    }

    courses.append(new_course)

    return {
        "message": "Thêm khóa học thành công",
        "data": new_course
    }

@app.get("/courses")
def get_courses(keyword: str = None,
                min_fee: int = None,
                max_fee: int = None):

    result = courses

    if keyword:
        result = [
            c for c in result
            if keyword.lower() in c["name"].lower()
            or keyword.lower() in c["code"].lower()
        ]

    if min_fee is not None:
        result = [c for c in result if c["fee"] >= min_fee]

    if max_fee is not None:
        result = [c for c in result if c["fee"] <= max_fee]

    return {
        "message": "Danh sách khóa học",
        "data": result
    }

@app.get("/courses/{course_id}")
def get_course(course_id: int):
    for course in courses:
        if course["id"] == course_id:
            return course

    return {"message": "Course not found"}

@app.put("/courses/{course_id}")
def update_course(course_id: int, new_course: Course):

    for course in courses:

        if course["id"] == course_id:

            for c in courses:
                if c["code"] == new_course.code and c["id"] != course_id:
                    return {"message": "Code đã tồn tại"}

            if new_course.name == "":
                return {"message": "Name không được rỗng"}

            if new_course.duration <= 0:
                return {"message": "Duration phải lớn hơn 0"}

            if new_course.fee < 0:
                return {"message": "Fee phải lớn hơn hoặc bằng 0"}

            course["code"] = new_course.code
            course["name"] = new_course.name
            course["duration"] = new_course.duration
            course["fee"] = new_course.fee

            return {
                "message": "Cập nhật thành công",
                "data": course
            }

    return {"message": "Course not found"}


@app.delete("/courses/{course_id}")
def delete_course(course_id: int):

    for course in courses:
        if course["id"] == course_id:
            courses.remove(course)
            return {"message": "Xóa thành công"}

    return {"message": "Course not found"}