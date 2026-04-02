import pandas as pd
from .models import StudentRaw, StudentClean

def run_etl():
    # EXTRACT
    data = pd.read_csv("students.csv")
    for _, row in data.iterrows():
        StudentRaw.objects.create(
            student_id=row['id'],
            name=row['name'],
            course=row['course']
        )

    # TRANSFORM
    raw_data = StudentRaw.objects.all()
    cleaned_data = []
    for student in raw_data:
        name = student.name if student.name else "Unknown"
        course = student.course if student.course else "Not Assigned"
        cleaned_data.append({
            "student_id": student.student_id,
            "full_name": name.title(),
            "course": course.upper()
        })

    # LOAD
    for row in cleaned_data:
        StudentClean.objects.create(
            student_id=row['student_id'],
            full_name=row['full_name'],
            course=row['course']
        )