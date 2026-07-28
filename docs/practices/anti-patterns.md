# Common Anti-Patterns

Things that look like progress but aren't.

## "It works in the notebook, ship it"

Shipping a notebook's `.pkl` output directly, with no versioning, no packaging, and no test of whether the training environment matches production. It works — until someone can't reproduce which data or code produced that exact file.

**Fix:** every model that reaches production traces back to a specific data version and code commit — see [Versioning](checklist.md#versioning).

## Manual retraining via "someone remembers to run it"

Retraining that depends on a person's memory or calendar reminder rather than a scheduled or trigger-based pipeline. This silently stops happening the moment that person goes on vacation or leaves the team.

**Fix:** automate retraining via [CT](../concepts/ci-cd-ct.md#ct-continuous-training) — schedule-based at minimum, drift-triggered ideally.

## Monitoring accuracy only when someone complains

Treating "no one has complained" as equivalent to "the model is fine." Model degradation is silent by nature — see [Model & Data Drift](../concepts/drift.md) — so the absence of complaints means the monitoring gap hasn't been noticed yet, not that everything is fine.

**Fix:** proactive drift monitoring on input distributions, independent of whether users are vocal.

## One giant all-in-one platform, adopted before it's needed

Standing up a full Kubeflow cluster for a two-person team with one model in production. The operational overhead of running the platform exceeds the complexity of the problem it's meant to solve.

**Fix:** match tooling to actual scale — see [Tool Landscape](../tools/landscape.md#how-to-choose-in-general").

## Treating the model registry as optional

Skipping a model registry because "we only have one model right now." This is exactly the moment to start — retrofitting a registry after five models and three retraining cycles is far more painful than starting with one from day one.

**Fix:** even a single-model project benefits from MLflow's built-in registry — it costs almost nothing to set up.

## No rollback plan

Deploying model updates with no way to instantly revert to the previous version if something goes wrong in production. By the time the team improvises a rollback, real users have already been affected.

**Fix:** treat model rollback with the same seriousness as code rollback — it should be a single command, not an emergency meeting.
