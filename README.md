# Summit Ridge Leisure Group — Operational Intelligence

> A fictional management-consulting case study. Every company, resort, observation and modeled outcome is synthetic.

## Business context

Summit Ridge Leisure Group operates three fictional mountain resorts. The case examines seasonal demand, weather disruption, parking scarcity, shuttles, staffing, mountain operations, profitability and guest satisfaction. The core decision is whether to expand parking or improve access management first.

## Key findings

* Peak-day parking, rather than average annual capacity, is the portfolio’s primary bottleneck.
* Reservations, peak pricing and shuttles are reversible levers that improve control before capital-intensive expansion.
* The integrated access strategy has the highest **modeled** five-year NPV ($5.6M at 9%); it is a scenario output, not a realized benefit.

## Deliverables

| Location | Contents |
|---|---|
| `data/` | Reproducible daily CSV datasets (2023–2025) and investment register |
| `src/generate_project.py` | Single seeded simulation and deliverable generator |
| `notebooks/` | Five analysis notebooks: operations, forecast, capacity, resources and parking strategy |
| `outputs/` | Dashboard, charts, Excel model, consulting report and executive deck |
| `docs/` | Business problem definition, assumptions and data dictionary |

## Reproduce

1. Create a Python 3.12+ environment.
2. Install dependencies: `pip install -r requirements.txt`
3. Run: `python src/generate_project.py`

The generator uses seed `2026`. It overwrites generated outputs with the same deterministic scenario. Excel formulas are intentionally retained for user-editable assumptions and scenario review.

## Analytical limitations

This is not a forecast of real resorts. It excludes site engineering, entitlement, actual customer research, local weather observations, regulation and competitive response. Validate each assumption with observed data and specialist review before taking an investment decision.
