# CI/CD/CT Explained

MLOps extends the familiar CI/CD from software with a third pipeline: **CT — Continuous Training**.

## CI — Continuous Integration

Same as traditional software, plus ML-specific checks:

- Unit tests for data preprocessing code
- Data validation tests (schema checks, null checks, value-range checks)
- Model validation tests (e.g., "the new model must not regress accuracy by more than 1% vs. the current production model")

```yaml
# Example: a data validation step in a CI pipeline
- name: Validate training data schema
  run: python scripts/validate_data.py --input data/train.csv --schema schema.json
```

## CD — Continuous Delivery/Deployment

Packaging and deploying the model artifact. Unlike a stateless web app, ML deployments often use **gradual rollout strategies**:

| Strategy | How it works | When to use |
|---|---|---|
| **Shadow deployment** | New model runs alongside the old one, but its predictions aren't served to users — only logged for comparison | High-risk changes, want to observe before committing |
| **Canary deployment** | New model serves a small % of traffic (e.g., 5%), gradually increased | Standard rollout for most model updates |
| **Blue-green** | Full switch, with instant rollback capability | Low-risk changes, need simplicity over gradual validation |

## CT — Continuous Training

The pipeline that automatically retrains the model when triggered by:

- A schedule (e.g., weekly retraining on fresh data)
- A drift alert (see [Model & Data Drift](drift.md))
- A performance drop detected once ground-truth labels arrive

```yaml
# Example: a scheduled retraining trigger
on:
  schedule:
    - cron: "0 3 * * 1"  # every Monday at 3am
jobs:
  retrain:
    steps:
      - run: python train.py --data data/latest.csv
      - run: python evaluate.py --compare-to production
      - run: python register_model.py --if-better
```

## Putting it together

CI catches bad code and bad data before they ship. CD ships the model safely. CT keeps the model from going stale. All three run continuously, feeding into the [model lifecycle](model-lifecycle.md).
