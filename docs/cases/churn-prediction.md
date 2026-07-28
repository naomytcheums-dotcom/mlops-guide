# Case Study: Churn Prediction in Production

This walkthrough takes a customer churn classifier from a notebook to a monitored, containerized production service — applying every concept from this guide. All code referenced here lives in [`examples/churn-pipeline`](https://github.com/YOUR_USERNAME/mlops-guide/tree/main/examples/churn-pipeline).

## The scenario

A subscription business wants to predict which customers are likely to cancel next month, so the retention team can reach out proactively. A data scientist has a notebook with a working `scikit-learn` model at ~84% accuracy. Our job: make it production-ready.

## Step 1 — Version the training data

```bash
dvc init
dvc add data/customers.csv
git add data/customers.csv.dvc .gitignore
git commit -m "Track training data with DVC"
```

Now every model can be traced back to the exact dataset version that produced it — critical when someone asks "why did the model's predictions change last Tuesday?"

## Step 2 — Track the experiment

```python
import mlflow
import mlflow.sklearn
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score

mlflow.set_experiment("churn-prediction")

with mlflow.start_run():
    model = RandomForestClassifier(n_estimators=200, max_depth=8, random_state=42)
    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    mlflow.log_param("n_estimators", 200)
    mlflow.log_param("max_depth", 8)
    mlflow.log_metric("accuracy", accuracy_score(y_test, preds))
    mlflow.log_metric("f1_score", f1_score(y_test, preds))
    mlflow.sklearn.log_model(model, "model")
```

Every run is now comparable in the MLflow UI — no more `model_v2_final_FINAL.pkl` files.

## Step 3 — Validate before promoting

```python
# scripts/validate_model.py
def validate_new_model(new_metrics, production_metrics, min_improvement=-0.01):
    """Reject the new model if it regresses accuracy by more than 1%."""
    delta = new_metrics["accuracy"] - production_metrics["accuracy"]
    if delta < min_improvement:
        raise ValueError(f"New model regresses accuracy by {abs(delta):.2%} — rejected.")
    return True
```

This runs in CI on every pull request that touches training code — see [CI/CD/CT Explained](../concepts/ci-cd-ct.md).

## Step 4 — Package it

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY model/ model/
COPY serve.py .
EXPOSE 8000
CMD ["uvicorn", "serve:app", "--host", "0.0.0.0", "--port", "8000"]
```

## Step 5 — Serve it

```python
# serve.py
from fastapi import FastAPI
import mlflow.sklearn
import pandas as pd

app = FastAPI()
model = mlflow.sklearn.load_model("model/")

@app.post("/predict")
def predict(customer: dict):
    df = pd.DataFrame([customer])
    probability = model.predict_proba(df)[0][1]
    return {"churn_probability": round(float(probability), 4)}
```

## Step 6 — Monitor it

```python
# monitor.py — run on a schedule against a rolling window of recent predictions
from scipy.stats import ks_2samp

def check_input_drift(reference_df, live_df, features, threshold=0.05):
    drifted = []
    for feature in features:
        _, p_value = ks_2samp(reference_df[feature], live_df[feature])
        if p_value < threshold:
            drifted.append(feature)
    return drifted
```

If drift is detected on key features (e.g., `monthly_charges`, `tenure_months`), an alert fires and a retraining job is triggered — closing the loop described in the [Model Lifecycle](../concepts/model-lifecycle.md).

## What this demonstrates

- **Reproducibility**: any prediction can be traced back to a specific model version, trained on a specific data version.
- **Safety**: a regressing model can't reach production — CI blocks it.
- **Observability**: drift is caught by automated checks, not by a customer complaining that recommendations got worse.

## Full runnable example

The complete, working version of this pipeline — training script, Dockerfile, serving API, and drift monitor — is in [`examples/churn-pipeline`](https://github.com/YOUR_USERNAME/mlops-guide/tree/main/examples/churn-pipeline) in this repository. Clone it and run `docker build` to see it end to end.
