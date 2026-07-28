# mlops-guide — The Practical MLOps Guide

A hands-on MLOps guide: concepts, tool comparisons, a full production case study, and runnable code — not just slideware.

📖 **[Read the guide →](https://YOUR_USERNAME.github.io/mlops-guide/)**

## What's inside

- **Concepts** — what MLOps actually means, the model lifecycle, CI/CD/CT, model & data drift
- **Tools** — honest, criteria-based comparisons (MLflow vs. W&B vs. Neptune, Airflow vs. Kubeflow vs. Prefect)
- **Case Study** — a churn prediction model taken from notebook to a monitored, containerized production service
- **Best Practices** — a checklist, common anti-patterns, and an MLOps Maturity Model self-assessment
- **Runnable code** — see [`examples/churn-pipeline`](examples/churn-pipeline) for the full working pipeline behind the case study: training with MLflow, CI validation, FastAPI serving, Docker packaging, and drift monitoring

## Why this project

Most MLOps content stays theoretical. This guide is built to be applied — every concept links to real code, and the case study is a pipeline you can actually clone and run, not a diagram.

Designed to help data science and ML teams move from ad hoc model shipping to a reliable, monitored MLOps practice.

## Running the docs locally

```bash
pip install -r requirements.txt
mkdocs serve
```

Then open `http://127.0.0.1:8000`.

## Running the example pipeline

See [`examples/churn-pipeline/README.md`](examples/churn-pipeline/README.md).

## Deployment

This site auto-deploys to GitHub Pages via GitHub Actions (`.github/workflows/deploy.yml`) on every push to `main`. See [DEPLOY.md](DEPLOY.md) for the one-time setup.

## Tech stack

- [MkDocs Material](https://squidfunk.github.io/mkdocs-material/) — documentation site
- MLflow, scikit-learn, FastAPI, Docker — example pipeline
- GitHub Actions + GitHub Pages — CI/CD and hosting

## License

MIT
