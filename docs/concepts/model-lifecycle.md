# The Model Lifecycle

A production ML model doesn't end at `model.fit()`. Here's the full loop.

```
 ┌─────────────┐     ┌─────────────┐     ┌──────────────┐     ┌─────────────┐
 │   Data      │ --> │  Training & │ --> │  Validation  │ --> │  Packaging  │
 │  Collection │     │  Experiment │     │   & Testing  │     │(containerize)│
 │ & Versioning│     │  Tracking   │     │              │     │             │
 └─────────────┘     └─────────────┘     └──────────────┘     └──────┬──────┘
        ^                                                             │
        │                                                             v
 ┌──────┴──────┐     ┌─────────────┐     ┌──────────────┐     ┌─────────────┐
 │  Retraining │ <-- │  Monitoring │ <-- │   Serving    │ <-- │ Deployment  │
 │  Trigger    │     │ & Alerting  │     │  (inference) │     │  (CD)       │
 └─────────────┘     └─────────────┘     └──────────────┘     └─────────────┘
```

## Stage by stage

**1. Data collection & versioning**
: Raw data is captured and versioned (e.g., with DVC or a data lakehouse with time-travel). Without this, step 6 below is impossible.

**2. Training & experiment tracking**
: Every training run logs its hyperparameters, metrics, and artifacts (e.g., via MLflow or Weights & Biases) — see [Experiment Tracking Compared](../tools/experiment-tracking.md).

**3. Validation & testing**
: Beyond accuracy — testing for bias, edge cases, and regression against the previous production model ("does the new model actually beat the old one on real traffic samples?").

**4. Packaging**
: The model, its dependencies, and its serving code are containerized (Docker) so "works on my laptop" becomes "works everywhere."

**5. Deployment (CD)**
: The container is deployed behind an API, often with a gradual rollout strategy (canary or shadow deployment) rather than a big-bang switch.

**6. Serving**
: The model responds to real requests. This is also where you log inputs/outputs for monitoring.

**7. Monitoring & alerting**
: Track prediction latency, input distribution drift, and (when ground truth becomes available) accuracy decay. See [Model & Data Drift](drift.md).

**8. Retraining trigger**
: When monitoring detects drift beyond a threshold, retraining is triggered — automatically or as a human-reviewed alert — closing the loop back to stage 1.

## See it applied

The [Churn Prediction case study](../cases/churn-prediction.md) walks through this exact loop with real code.
