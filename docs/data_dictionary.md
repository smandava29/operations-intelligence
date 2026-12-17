# Data dictionary

| File | Grain | Key fields | Purpose |
|---|---|---|---|
| `resorts.csv` | Resort | capacity, spaces, lifts, ticket price | Physical and commercial master data |
| `calendar.csv` | Day | holiday, school break, season, peak | Demand calendar drivers |
| `weather_daily.csv` | Resort-day | snowfall, wind, road condition, disruption | Weather/access drivers |
| `visitor_demand_daily.csv` | Resort-day | visitors, forecast, lost visitors, utilization | Demand and capacity |
| `parking_operations_daily.csv` | Resort-day | demand, parked, turnaways, utilization, search time | Parking operations |
| `transportation_daily.csv` | Resort-day | riders, trips, wait, cost | Shuttle performance |
| `workforce_daily.csv` | Resort-day | required, scheduled, actual, labor cost | Workforce productivity |
| `mountain_operations_daily.csv` | Resort-day | lifts open, availability, downtime | Mountain operating readiness |
| `guest_experience_daily.csv` | Resort-day | satisfaction, NPS, complaints | Guest experience |
| `financial_daily.csv` | Resort-day | revenue, costs, operating profit | Financial performance |
| `capital_investment_opportunities.csv` | Opportunity | capex, benefit type, useful life | Investment register |

Indicators are 0/1. Currency fields are USD. Satisfaction uses a five-point scale and NPS is a modeled -100 to +100 measure.
