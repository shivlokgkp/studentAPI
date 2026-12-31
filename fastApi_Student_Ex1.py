from fastapi import FastAPI, HTTPException
app = FastAPI(title="Student Information API")
students = {
101: {"name": "Aarav", "class": "12", "section": "A"},
102: {"name": "Meera", "class": "12", "section": "B"},
103: {"name": "Kabir", "class": "12", "section": "A"}
}
@app.get("/")
def home():
 return {"message": "Student Information API"}

@app.get("/students")
def all_students():
 return students

@app.get("/students/{roll_no}")
def find_student(roll_no: int):
  if roll_no not in students:
    raise HTTPException(status_code=404, detail="Student not found")
  return {"roll_no": roll_no, **students[roll_no]}

@app.post("/students/{roll_no}")
def add_or_update_student(
    roll_no: int,
    name: str,
    student_class: str,
    section: str
):
    if roll_no not in students:
        raise HTTPException(status_code=404, detail="Student already exist")
      
    students[roll_no] = {
        "name": name,
        "class": student_class,
        "section": section
    }

    return {
        "message": "Student added or updated successfully",
        "student": students[roll_no]
    }

@app.put("/students/{roll_no}")
def add_or_update_student(
    roll_no: int,
    name: str,
    student_class: str,
    section: str
):
    students[roll_no] = {
        "name": name,
        "class": student_class,
        "section": section
    }

    return {
        "message": "Student added or updated successfully",
        "student": students[roll_no]
    }

