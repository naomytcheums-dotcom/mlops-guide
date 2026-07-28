# Orchestration Compared

## Airflow vs. Kubeflow Pipelines vs. Prefect

| Criterion | Airflow | Kubeflow Pipelines | Prefect |
|---|---|---|---|
| **Primary use case** | General-purpose workflow orchestration (not ML-specific) | ML-specific pipelines on Kubernetes | General-purpose, modern alternative to Airflow |
| **Infrastructure requirement** | A scheduler + workers (VM or Kubernetes) | Requires a Kubernetes cluster | Lightweight — can run locally or distributed |
| **Learning curve** | Moderate — DAG syntax is dated but well-documented | Steep — you need Kubernetes fluency first | Gentle — pure Python, feels natural |
| **ML-specific features** | None built-in (you bolt them on) | Strong — built for ML pipeline steps, artifacts, metadata tracking | Some, via integrations |
| **Best fit** | Teams already using Airflow for data engineering, want ML pipelines in the same system | Teams already on Kubernetes, want tight integration with K8s-native ML tooling | Teams wanting fast setup and a modern Python-first developer experience |

## The honest trade-off

**Airflow** is the incumbent — huge community, battle-tested, and if your data engineering team already runs it, adding ML pipelines to the same orchestrator avoids maintaining two systems. Its downside is that it wasn't designed for ML: passing large artifacts (like trained models) between tasks is clunky compared to purpose-built tools.

**Kubeflow Pipelines** is the "correct" choice if you're already deep in Kubernetes — it treats models and datasets as first-class citizens, not files bolted onto a generic DAG. The cost is real: standing up and maintaining a Kubeflow cluster is a project in itself, and it's overkill for a small team.

**Prefect** is the pragmatic middle ground for teams that find Airflow's DAG syntax dated and don't want to touch Kubernetes. It's genuinely fast to get running, but its ML-specific ecosystem (model registries, artifact tracking) is thinner than Kubeflow's.

## Recommendation

- **Portfolio project / solo developer?** Prefect — you'll have something running in an afternoon, no cluster required.
- **Already running Airflow for data pipelines?** Extend it rather than adding a second orchestrator.
- **Already on Kubernetes, need tight ML-native integration?** Kubeflow Pipelines.
