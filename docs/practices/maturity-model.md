# MLOps Maturity Model

A self-assessment grid to see where your team actually stands — and what the next concrete step is. Be honest, not aspirational.

## Level 0 — Manual / "Notebook in Production"

- Models are trained in notebooks and deployed by manually copying a `.pkl` file
- No versioning of data, code, or models
- "Monitoring" means someone checks a dashboard occasionally, if they remember

**Next step:** version your training data and log experiments with a free tool like MLflow. See [Versioning](practices/checklist.md#versioning).

## Level 1 — Repeatable Training

- Training is a script, not a notebook — can be re-run reliably
- Experiments are tracked (MLflow, W&B, or similar)
- Deployment is still manual, but at least the model artifact is reproducible

**Next step:** containerize the model and automate deployment — see [CD](concepts/ci-cd-ct.md#cd-continuous-deliverydeployment).

## Level 2 — Automated Deployment

- Model packaging and deployment are automated (CI/CD)
- New models are validated against production before promotion
- Rollback is a single command, not an emergency

**Next step:** add monitoring for input drift, not just uptime — see [Model & Data Drift](concepts/drift.md).

## Level 3 — Monitored & Observable

- Input drift and prediction distribution are actively monitored
- Alerts fire when drift crosses a defined threshold
- Business metrics (not just model metrics) are tracked alongside the model

**Next step:** close the loop — connect monitoring alerts to automated retraining.

## Level 4 — Continuous Training (Full Loop)

- Retraining is triggered automatically by schedule or drift detection
- The full lifecycle (data → train → validate → deploy → monitor → retrain) runs with minimal manual intervention
- A new team member could onboard by reading pipeline code, not by asking around

## How to use this

1. Score your current project honestly against each level's criteria — most teams are lower than they think.
2. Don't try to jump straight to Level 4. Each level's "next step" is deliberately the *smallest* move that unlocks the next level.
3. Revisit this quarterly — maturity tends to erode without deliberate maintenance, just like the models themselves.
