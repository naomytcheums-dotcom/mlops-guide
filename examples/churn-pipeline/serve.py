"""
serve.py — Serve the churn prediction model via a REST API.

Run locally:
    uvicorn serve:app --reload

Run in Docker: see Dockerfile in this directory.
"""
import mlflow.sklearn
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Churn Prediction API")
model = mlflow.sklearn.load_model("model/")


class Customer(BaseModel):
    tenure_months: int
    monthly_charges: float
    total_charges: float
    contract_type: str
    support_tickets_last_90d: int


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict")
def predict(customer: Customer):
    df = pd.DataFrame([customer.model_dump()])
    probability = model.predict_proba(df)[0][1]
    return {
        "churn_probability": round(float(probability), 4),
        "will_likely_churn": bool(probability >= 0.5),
    }
