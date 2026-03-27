from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import random

app = FastAPI(title="Jackson Steel ML Microservice")

class FactoryData(BaseModel):
    transaction_id: str
    machine_id: str
    raw_material_qty: float
    raw_material_cost: float
    production_output: float
    machine_hours: float

class PayrollData(BaseModel):
    employee_id: str
    department: str
    salary: float
    attendance_days: int
    overtime_hours: float
    bank_account: str

@app.get("/")
def read_root():
    return {"status": "ML Microservice is running"}

@app.post("/predict/factory")
def predict_factory(data: FactoryData):
    # Dummy ML inference logic for Demo
    anomaly_score = random.random()
    is_anomaly = anomaly_score > 0.85
    
    explanation = None
    if is_anomaly:
        explanations = [
            "High material cost deviation detected.",
            "Production output unusually low for machine hours.",
            "Raw material quantity disproportionate to output."
        ]
        explanation = random.choice(explanations)
        
    return {
        "is_anomaly": is_anomaly,
        "anomaly_score": anomaly_score,
        "anomaly_explanation": explanation
    }

@app.post("/predict/payroll")
def predict_payroll(data: PayrollData):
    # Dummy ML inference logic for Demo
    anomaly_score = random.random()
    is_anomaly = anomaly_score > 0.90
    
    explanation = None
    if is_anomaly:
        explanations = [
            "Salary significantly higher than department average.",
            "Excessive overtime hours flagged.",
            "Duplicate bank account detected across multiple employees."
        ]
        explanation = random.choice(explanations)
        
    return {
        "is_anomaly": is_anomaly,
        "anomaly_score": anomaly_score,
        "anomaly_explanation": explanation
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
