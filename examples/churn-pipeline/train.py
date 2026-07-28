"""
train.py — Train a churn prediction model with full experiment tracking.

Usage:
    python train.py --data data/customers.csv
"""
import argparse
import mlflow
import mlflow.sklearn
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score


def load_data(path: str):
    df = pd.read_csv(path)
    X = df.drop(columns=["customer_id", "churned"])
    y = df["churned"]
    return train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)


def train(data_path: str, n_estimators: int = 200, max_depth: int = 8):
    X_train, X_test, y_train, y_test = load_data(data_path)

    mlflow.set_experiment("churn-prediction")

    with mlflow.start_run():
        model = RandomForestClassifier(
            n_estimators=n_estimators,
            max_depth=max_depth,
            random_state=42,
        )
        model.fit(X_train, y_train)
        preds = model.predict(X_test)

        metrics = {
            "accuracy": accuracy_score(y_test, preds),
            "f1_score": f1_score(y_test, preds),
            "precision": precision_score(y_test, preds),
            "recall": recall_score(y_test, preds),
        }

        mlflow.log_param("n_estimators", n_estimators)
        mlflow.log_param("max_depth", max_depth)
        for name, value in metrics.items():
            mlflow.log_metric(name, value)

        mlflow.sklearn.log_model(model, "model")

        print("Training complete. Metrics:")
        for name, value in metrics.items():
            print(f"  {name}: {value:.4f}")

        return metrics


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", required=True, help="Path to training CSV")
    parser.add_argument("--n_estimators", type=int, default=200)
    parser.add_argument("--max_depth", type=int, default=8)
    args = parser.parse_args()

    train(args.data, args.n_estimators, args.max_depth)
