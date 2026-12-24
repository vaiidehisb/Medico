import json
from pathlib import Path as FilePath

from fastapi import FastAPI, HTTPException, Path as PatientPath, Query

app = FastAPI()


def load_data():
    data_file = FilePath(__file__).with_name("patients.json")
    with data_file.open("r") as f:
        return json.load(f)


@app.get("/")
def hello():
    return {"message": "Patient Management System API!"}


@app.get("/about")
def about():
    return {"message": "This is a simple API for managing patient data."}


@app.get("/view")
def view_patients():
    return load_data()


@app.get('/patient/{patient_id}')
def view_patient(patient_id: str = PatientPath(..., description="The ID of the patient to retrieve")):
    patients = load_data()
    for patient in patients:
        if patient['id'] == patient_id:
            return patient
    raise HTTPException(status_code=404, detail="Patient not found")


@app.get('/sort')
def sort_patients(
    sort_by: str = Query(..., description="Field to sort by: id, name, age, gender, or condition"),
    order: str = Query("asc", description="Sort order: asc or desc"),
):
    valid_fields = ['id', 'name', 'age', 'gender', 'condition']
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail=f"Invalid sort field: {sort_by}. Valid fields are: {', '.join(valid_fields)}")

    if order not in ['asc', 'desc']:
        raise HTTPException(status_code=400, detail=f"Invalid order: {order}. Valid orders are: 'asc', 'desc'")

    patients = load_data()
    if sort_by not in patients[0]:
        raise HTTPException(status_code=400, detail=f"Invalid sort field: {sort_by}")
    sorted_patients = sorted(
        patients,
        key=lambda patient: patient[sort_by],
        reverse=order == "desc",
    )
    return sorted_patients