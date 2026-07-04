# ML / data science flow

Optional path when work involves **models, datasets, offline evaluation, or ML in production**. Runs inside the standard dev-flow — does not replace QA, docs, or release gates.

## When to activate

- New model, ranking, recommendation, forecasting, or classification feature  
- Changing features, labels, or training data for an existing model  
- Model serving, retraining pipelines, batch scoring, drift monitoring  
- "Is this model good enough?" or metric definition questions  

## Default ML pipeline

```
pm-planner → staff-data-scientist → staff-architect → staff-ml-engineer → backend-dev (if needed) → qa-reviewer → doc-writer → devops-release
     ↑              ↑                      ↑                  ↑
   scope        metrics/EDA           ML system design    pipelines/serving
```

## Role boundaries

| Role | Owns | Does not own |
| --- | --- | --- |
| `staff-data-scientist` | Metrics, EDA, experiment design, offline eval, model selection guidance | Production serving, CI/CD for models |
| `staff-ml-engineer` | Training/scoring pipelines, serving, artifacts, MLOps hooks | Product specs, UI, arbitrary backend features |
| `staff-architect` | ML subsystem boundaries, data flow, ADRs vs existing stack | Notebook EDA, hyperparameter tuning |
| `backend-dev` | Non-ML API glue, domain logic integration | Model training science |

## Short paths

| Situation | Path |
| --- | --- |
| EDA / metrics only | `staff-data-scientist` → PM or architect |
| Serving change, metrics unchanged | `staff-ml-engineer` → QA |
| ML spike / POC | DS → (optional ML eng) → stop; new plan before prod |
| No ML in scope | Skip this doc; standard dev-flow |

## QA additions for ML

`qa-reviewer` should check: eval evidence matches claimed metric; leakage risks; fallback behavior; prod promotion approval when required.

## Loop-backs

- `staff-ml-engineer` → `staff-data-scientist` (metrics insufficient)  
- `staff-data-scientist` → `pm-planner` (problem ill-defined)  
- Implementer → `staff-ml-engineer` (serving bug vs model bug)
