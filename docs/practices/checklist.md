# Best Practices Checklist

A practical checklist you can run against your own project today. Organized by the four pillars from [What is MLOps](../concepts/what-is-mlops.md).

## Versioning

- [ ] Training data is versioned (DVC, LakeFS, or equivalent) — not just "the CSV in the shared drive"
- [ ] Every trained model is logged with the exact code commit, data version, and hyperparameters that produced it
- [ ] Model artifacts are stored in a registry, not scattered `.pkl` files with names like `final_v3_USE_THIS.pkl`

## Automation (CI/CD/CT)

- [ ] New model versions are automatically validated against the current production model before promotion
- [ ] Data validation runs in CI (schema checks, null checks, range checks) — bad data is caught before training, not after
- [ ] Deployment uses a gradual rollout strategy (canary or shadow), not a big-bang switch
- [ ] Retraining can be triggered without a human manually re-running notebook cells

## Monitoring

- [ ] Prediction latency and error rates are monitored like any other production service
- [ ] Input feature distributions are monitored for drift, independent of whether ground truth is available yet
- [ ] There's an alerting threshold and a defined owner for "what happens when drift is detected"
- [ ] Business metrics (not just model metrics) are tracked — a model can have great accuracy and still hurt the business if it's optimizing the wrong thing

## Team & process

- [ ] There's a documented process for rolling back a bad model deployment
- [ ] Model decisions that affect users are explainable enough to answer "why did the model predict this?" when asked
- [ ] On-call ownership for the model service is as clear as it is for any other production system

## Using this checklist

Score yourself honestly against each pillar, then check the [MLOps Maturity Model](maturity-model.md) to see where your team sits and what the next concrete step looks like.
