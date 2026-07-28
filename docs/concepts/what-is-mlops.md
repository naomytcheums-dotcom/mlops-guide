# What is MLOps?

MLOps (Machine Learning Operations) is the set of practices that takes a model from "it works on my laptop" to "it works reliably, for everyone, over time, in production."

## Why DevOps practices aren't enough

Traditional software is deterministic: the same code + the same input always produces the same output. ML systems add two extra dimensions that break this assumption:

- **Data changes over time** — the world your model was trained on drifts away from the world it's now predicting on.
- **Models degrade silently** — unlike a crashed server, a model that's gotten worse keeps returning answers. Nothing "breaks" in the traditional sense; accuracy just quietly erodes.

MLOps exists to manage those two extra dimensions, on top of everything DevOps already does.

## The three pillars

| Pillar | Question it answers |
|---|---|
| **Versioning** | Can I reproduce exactly which code + data + parameters produced this model? |
| **Automation (CI/CD/CT)** | Can I retrain, test, and redeploy without manual, error-prone steps? |
| **Monitoring** | Do I know when the model's real-world performance degrades — before my users do? |

## A common misconception

MLOps is **not** "DevOps but for ML engineers." It's a distinct discipline because the artifact being shipped (a trained model) has different failure modes than code: it can be technically "working" (no errors, no crashes) while being functionally wrong.

## Where to go next

- See how these pillars map to a real system in the [Model Lifecycle](model-lifecycle.md)
- Understand the automation layer in [CI/CD/CT Explained](ci-cd-ct.md)
- Understand the monitoring layer in [Model & Data Drift](drift.md)
