# Model & Data Drift

A model that was 95% accurate at launch can silently become 70% accurate six months later — with zero errors, zero crashes, and zero alerts, unless you're specifically watching for drift.

## Two kinds of drift

**Data drift (a.k.a. covariate shift)**
: The distribution of *input* data changes. Example: a churn model trained on pre-2024 customer behavior sees a shift after a pricing change — the inputs it now receives look statistically different from what it was trained on.

**Concept drift**
: The relationship between inputs and the *target* changes, even if inputs look the same. Example: the same customer behavior that used to predict "will churn" now predicts "won't churn" because a competitor exited the market.

## How to detect it

| Method | What it catches | Requires ground truth? |
|---|---|---|
| Statistical distance (e.g., Population Stability Index, KL divergence) on input features | Data drift | No |
| Monitoring prediction distribution over time | Both (indirect signal) | No |
| Accuracy/F1 on newly-labeled data | Both (direct signal) | Yes |
| Business metric correlation (e.g., predicted churn vs. actual churn rate) | Concept drift | Yes, but delayed |

## A minimal drift check (Python)

```python
from scipy.stats import ks_2samp

def check_drift(reference_data, current_data, feature, threshold=0.05):
    """Kolmogorov-Smirnov test: flags drift if p-value < threshold."""
    stat, p_value = ks_2samp(reference_data[feature], current_data[feature])
    return {
        "feature": feature,
        "drift_detected": p_value < threshold,
        "p_value": round(p_value, 4),
    }
```

## What to do when drift is detected

1. **Don't panic-retrain immediately.** Confirm it's not a data pipeline bug first (a broken upstream ETL job looks exactly like drift).
2. **Check if it's affecting the business metric**, not just the statistical distribution — some drift is harmless.
3. **If confirmed, trigger retraining** — see [CI/CD/CT](ci-cd-ct.md) — ideally on fresh, representative data.
4. **Re-validate before redeploying** — a retrained model isn't automatically better; compare it against the current production model.

## See it applied

The [Churn Prediction case study](../cases/churn-prediction.md) includes a working drift-monitoring setup.
