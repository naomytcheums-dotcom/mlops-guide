# Tool Landscape

MLOps tooling maps cleanly onto the [model lifecycle](../concepts/model-lifecycle.md) stages. Here's the landscape at a glance — detailed, criteria-based comparisons for the two most-debated categories are in the next pages.

| Lifecycle stage | Category | Popular tools |
|---|---|---|
| Data versioning | Data & feature versioning | DVC, LakeFS, Delta Lake |
| Training | Experiment tracking | MLflow, Weights & Biases, Neptune.ai |
| Training | Orchestration / pipelines | Airflow, Kubeflow Pipelines, Prefect |
| Packaging | Containerization | Docker, BentoML |
| Deployment | Model serving | FastAPI + Docker, Seldon Core, TorchServe, KServe |
| Monitoring | Observability | Evidently AI, WhyLabs, Prometheus + Grafana |
| Registry | Model registry | MLflow Model Registry, SageMaker Model Registry |

## How to choose, in general

1. **Start with what your team already knows.** A team fluent in Kubernetes benefits far more from Kubeflow than a two-person startup that will spend a month just standing up the cluster.
2. **Match the tool to your scale, not your ambition.** A single-model startup doesn't need a multi-tenant feature store — it needs a versioned CSV and a good README, honestly.
3. **Prefer tools that compose over all-in-one platforms**, unless you specifically want to buy into one vendor's ecosystem end-to-end (e.g., SageMaker, Vertex AI).

## Deep-dive comparisons

- [Experiment Tracking Compared](experiment-tracking.md) — MLflow vs. Weights & Biases vs. Neptune.ai
- [Orchestration Compared](orchestration.md) — Airflow vs. Kubeflow Pipelines vs. Prefect
