from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

students = {
  "S001": {"name": "Anand Mansabdar", "marks": 85, "grade": "A"},
  "S002": {"name": "Keshav", "marks": 88, "grade": "A"},
  "S003": {"name": "Parth", "marks": 91, "grade": "A+"},
}

@app.get("/student/{student_id}")
def get_student(student_id: str):
  if student_id not in students:
    raise HTTPException(detail="Student ID not found", status_code=404)
  
  return students[student_id]


# Error Handling while using POST methods
class MarksSchema(BaseModel):
  student_id: str
  marks: int
  subject: str
  
@app.post("/submit-marks/{student_id}")
def submit_marks(submit: MarksSchema):
  if submit.student_id not in students:
    raise HTTPException(status_code=404, detail=f"Student not found with id:{submit.student_id}")
  
  if submit.marks > 100 or submit.marks < 0:
    raise HTTPException(status_code=400, detail="Marks can neither be less than 0 or greater than 100")
  
  if (submit.subject).strip() == "":
    raise HTTPException(status_code=400, detail="Subject cannot be empty")
  
  
  students[submit.student_id]["marks"] = submit.marks
  
  return {
    "message": "Marks submitted successfully",
    "student": students[submit.student_id]["name"],
    "subject": submit.subject,
    "marks": students[submit.student_id]["marks"],
  }