# Experiment Tracking Compared

## MLflow vs. Weights & Biases vs. Neptune.ai

| Criterion | MLflow | Weights & Biases | Neptune.ai |
|---|---|---|---|
| **Cost** | Free, open source (self-hosted) | Free tier, then paid per-seat | Free tier, then paid per-seat |
| **Setup effort** | Low — `pip install mlflow`, run locally in minutes | Low — hosted, sign up and go | Low — hosted, sign up and go |
| **Self-hosting** | Yes, full control | Limited (enterprise only) | Limited (enterprise only) |
| **UI / visualization quality** | Functional, basic | Excellent — best-in-class dashboards | Very good, close second |
| **Team collaboration features** | Basic | Strong (reports, comments, team dashboards) | Strong |
| **Model registry included** | Yes, built-in | Yes | Yes |
| **Learning curve** | Gentle | Gentle | Gentle |
| **Best fit** | Teams wanting full control / on-prem / no vendor lock-in | Teams that value visualization and collaboration UX above all | Teams wanting a middle ground with strong integrations |

## The honest trade-off

**MLflow** wins on cost and control — you own your infrastructure, no data leaves your servers, and it's genuinely free at scale. The cost is a less polished UI and more setup work if you want the full deployment (tracking server + artifact store + registry).

**Weights & Biases** wins on developer experience. If your team is spending real time squinting at MLflow's default UI trying to compare 50 runs, W&B's comparison views pay for themselves in saved time — but you're paying per seat, and your experiment data lives on their servers.

**Neptune.ai** sits between the two — strong integrations (especially with PyTorch Lightning and Hugging Face) and solid collaboration features, at a price point that's often more predictable than W&B at scale.

## Recommendation

- **Solo project or portfolio project?** MLflow — free, and it's the tool most likely to already be running in a company you interview at.
- **Small team, budget available, UX matters?** Weights & Biases.
- **Mid-size team, heavy Hugging Face / PyTorch Lightning usage?** Neptune.ai.

The [Churn Prediction case study](../cases/churn-prediction.md) uses MLflow for exactly the "portfolio project" reason above.
