# Churn Pipeline — Runnable Example

The complete, working code behind the [Churn Prediction case study](https://YOUR_USERNAME.github.io/mlops-guide/cases/churn-prediction/).

## What's here

| File | Purpose |
|---|---|
| `train.py` | Trains the model with MLflow experiment tracking |
| `validate_model.py` | CI gate — blocks a regressing model from being promoted |
| `serve.py` | FastAPI service exposing `/predict` |
| `monitor.py` | Drift check comparing live inputs to the training distribution |
| `Dockerfile` | Containerizes the serving API |

## Run it yourself

```bash
pip install -r requirements.txt

# 1. Train (expects a CSV with columns: customer_id, tenure_months,
#    monthly_charges, total_charges, contract_type, support_tickets_last_90d, churned)
python train.py --data data/customers.csv

# 2. Inspect experiments
mlflow ui   # open http://127.0.0.1:5000

# 3. Serve locally
uvicorn serve:app --reload

# 4. Or containerize and run
docker build -t churn-api .
docker run -p 8000:8000 churn-api
```

## Try a prediction

```bash
curl -X POST http://127.0.0.1:8000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "tenure_months": 3,
    "monthly_charges": 89.50,
    "total_charges": 268.50,
    "contract_type": "month-to-month",
    "support_tickets_last_90d": 4
  }'
```

## Note

This example uses a synthetic dataset structure to demonstrate the pipeline end to end. Swap in real data with the same schema to adapt it to an actual use case.
