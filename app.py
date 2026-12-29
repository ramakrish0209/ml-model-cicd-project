from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib
from pathlib import Path

app = FastAPI(title="Salary Prediction API")

# Load the trained model
model_path = Path(__file__).resolve().parent / "model.pkl"
model = joblib.load(model_path)

# Define input format
class SalaryInput(BaseModel):
    YearsExperience: float

# Health check
@app.get("/health")
def health():
    return {"status": "healthy"}

# Prediction endpoint
@app.post("/predict")
def predict_salary(df: SalaryInput):

    input_data = pd.DataFrame({
        "YearsExperience": [df.YearsExperience]
    })

    prediction = model.predict(input_data)

    return {
        "YearsExperience": df.YearsExperience,
        "PredictedSalary": float(prediction[0])
    }