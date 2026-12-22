from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Student Manager")


class StudentIn(BaseModel):
    name: str
    course: str


# In-memory storage (same style as your CRUD demo)
students: dict[int, dict] = {
    1: {"id": 1, "name": "Aarav", "course": "CS"},
    2: {"id": 2, "name": "Meera", "course": "Math"},
    3: {"id": 3, "name": "Karthik", "course": "Physics"},
    4: {"id": 4, "name": "Divya", "course": "CS"},
    5: {"id": 5, "name": "Aarav", "course": "CS"},
    6: {"id": 6, "name": "Meera", "course": "Math"},
    7: {"id": 7, "name": "Karthik", "course": "Physics"},
    8: {"id": 8, "name": "Divya", "course": "CS"},
    9: {"id": 9, "name": "Aarav", "course": "CS"},
    10: {"id": 10, "name": "Meera", "course": "Math"},
    11: {"id": 11, "name": "Karthik", "course": "Physics"},
    12: {"id": 12, "name": "Divya", "course": "CS"},
    
}
courses: dict[int, dict] = {
    1: {"id": 1, "name": "CS"},
    2: {"id": 2, "name": "Math"},
    3: {"id": 3, "name": "Physics"},
}


# 1. Reusable dependency (from Page 21)
def pagination(skip: int = 0, limit: int = 10):
    limit = min(limit, 100)  # safety cap in one place
    return {"skip": skip, "limit": limit}


# 2. Inject into multiple endpoints
@app.get("/students")
def list_students(page: dict = Depends(pagination)):
    items = list(students.values())
    start = page["skip"]
    end = start + page["limit"]
    return {
        "skip": page["skip"],
        "limit": page["limit"],
        "total": len(items),
        "items": items[start:end],
    }


@app.get("/courses")
def list_courses(page: dict = Depends(pagination)):
    items = list(courses.values())
    start = page["skip"]
    end = start + page["limit"]
    return {
        "skip": page["skip"],
        "limit": page["limit"],
        "total": len(items),
        "items": items[start:end],
    }


@app.get("/students/{sid}")
def get_one(sid: int):
    if sid not in students:
        raise HTTPException(404, "Student not found")
    return students[sid]


@app.post("/students", status_code=201)
def create_student(s: StudentIn):
    new_id = max(students.keys(), default=0) + 1
    students[new_id] = {"id": new_id, **s.model_dump()}
    return students[new_id]


@app.put("/students/{sid}")
def update_student(sid: int, s: StudentIn):
    if sid not in students:
        raise HTTPException(404, "Student not found")
    students[sid] = {"id": sid, **s.model_dump()}
    return students[sid]


@app.delete("/students/{sid}", status_code=204)
def delete_student(sid: int):
    if sid not in students:
        raise HTTPException(404, "Student not found")
    del students[sid]