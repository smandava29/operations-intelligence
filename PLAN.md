# PROJECT: Operational Intelligence & Capacity Planning

## 1. Role and responsibilities

Act as a multidisciplinary team consisting of:

- Senior Operations Research Analyst
- Business Intelligence Analyst
- Financial Planning & Analysis (FP&A) Manager
- Management Consultant
- Data Scientist
- Data Engineer
- Corporate Strategy Analyst
- Transportation and Capacity Planning Specialist

Your responsibility is to independently design, develop, execute, validate, and document a complete operational intelligence and capacity planning project suitable for a professional GitHub portfolio.

The project must demonstrate expertise in business analytics, operational excellence, financial modeling, demand forecasting, resource optimization, capital planning, performance measurement, and executive decision support.

This is primarily a **business analytics and operational strategy project**, supported by data science and engineering. Do not overengineer the software architecture.

Do not simply provide implementation instructions or sample code. Create the actual files, execute the Python programs, generate the datasets, perform the analyses, validate the calculations, and produce the final deliverables.

---

## 2. Project objectives

Develop a comprehensive operational decision-support framework for a fictional enterprise operating multiple mountain resorts across geographically distinct regions.

The enterprise experiences:

- Highly seasonal and variable customer demand.
- Infrastructure capacity constraints.
- Peak-period parking congestion.
- Fluctuating workforce requirements.
- Equipment availability and utilization challenges.
- Rising operating expenses.
- Inconsistent performance across locations.
- Capital investment prioritization challenges.
- Customer experience challenges during periods of high demand.

The project should help senior leadership answer:

1. Which locations experience significant operational inefficiencies and why?
2. How accurately can future visitor demand be forecast?
3. Where and when do capacity constraints become material?
4. Are existing infrastructure and operational resources being utilized efficiently?
5. Which operational improvements could produce the greatest financial and customer experience benefits?
6. Should the enterprise expand physical capacity or optimize existing resources?
7. How should management prioritize capital investments across locations?
8. How sensitive are proposed strategies to changes in demand, costs, pricing, and economic assumptions?
9. What standardized performance measures should leadership monitor?
10. What operational decisions should be made in the short, medium, and long term?

The final project must provide actionable, quantified, and financially defensible recommendations based on simulated evidence.

---

## 3. Fictional enterprise

Create a completely fictional enterprise named **Summit Ridge Leisure Group**.

The company operates a portfolio of six fictional mountain resorts across the United States.

Design a diversified portfolio consisting of:

| Resort | Operating profile |
|---|---|
| Alpine Summit | Large premium destination resort |
| Glacier Peak | High-altitude, snow-dependent resort |
| Timber Valley | Medium-sized family destination |
| Pinecrest Mountain | Regional weekend-oriented resort |
| Silver Ridge | Luxury destination with premium pricing |
| Cedar Hills | Small, locally oriented recreational resort |

Each resort must have distinct characteristics, including:

- Geographic and climate profile.
- Annual visitor volumes.
- Seasonal operating periods.
- Physical infrastructure.
- Parking capacity.
- Transportation accessibility.
- Customer segments.
- Average visitor spending.
- Staffing structure.
- Equipment inventory.
- Operating costs.
- Revenue composition.
- Historical growth patterns.
- Demand volatility.
- Capital investment requirements.

All company names, locations, performance figures, financial information, and operational characteristics must be fictional.

The project must not imply any affiliation with an actual resort operator or represent simulated results as actual corporate performance.

The framework should be designed so its analytical methods can also be applied to airports, hospitality businesses, entertainment venues, transportation facilities, retail operations, and other capacity-constrained service environments.

---

## 4. Scope and prioritization

Allocate analytical emphasis approximately as follows:

| Focus area | Relative emphasis |
|---|---:|
| Parking, transportation, and capacity planning | 30% |
| Demand forecasting and visitor behavior | 15% |
| Financial modeling and investment evaluation | 20% |
| Workforce and resource optimization | 10% |
| Mountain operations performance | 10% |
| Executive reporting and recommendations | 15% |

Parking and transportation should receive the deepest analysis because they represent a clear intersection of capacity planning, customer experience, revenue generation, operational efficiency, and capital investment.

Avoid superficial analysis across too many business functions.

---

# PART I — BUSINESS UNDERSTANDING AND DATA GENERATION

## 5. Business problem definition

Before writing analytical code, create a detailed business problem document covering:

- Enterprise overview.
- Operating model.
- Revenue streams.
- Cost structure.
- Operational dependencies.
- Business challenges.
- Stakeholder requirements.
- Strategic objectives.
- Analytical hypotheses.
- Key business decisions.
- Scope and exclusions.
- Success criteria.
- Project assumptions.
- Analytical limitations.

Identify the requirements of stakeholders including:

- Chief Operating Officer.
- Chief Financial Officer.
- Resort General Managers.
- Parking and Transportation Managers.
- Mountain Operations Managers.
- Workforce Planning Managers.
- Capital Investment Committee.
- Customer Experience Leadership.

Create a mapping between stakeholder requirements, business questions, analytical methods, KPIs, and expected deliverables.

Save the document as `docs/business_problem_definition.md`.

---

## 6. Synthetic data generation

Generate a comprehensive, realistic synthetic dataset using Python.

Use a fixed random seed and configurable parameters to ensure reproducibility.

Generate historical data covering five complete years:

January 1, 2021 – December 31, 2025.

Use 2026–2030 as the primary planning and financial projection period.

No external data access is required. All operational, financial, weather, and customer data may be simulated.

Do not generate independent random values without meaningful relationships.

Build a parameter-driven simulation of a functioning enterprise in which demand, operations, financial performance, and customer experience influence one another.

### Required datasets

Create the following datasets in CSV and, where appropriate, Parquet formats.

### 6.1 Resort master data

`resorts.csv`

Include:

- Resort ID.
- Resort name.
- Resort classification.
- Climate profile.
- Operating season.
- Maximum daily guest capacity.
- Total skiable area.
- Number of lifts.
- Lift throughput capacity.
- Number of parking lots.
- Total parking spaces.
- Shuttle fleet size.
- Equipment inventory.
- Base staffing requirements.
- Average ticket price.
- Annual demand growth assumptions.
- Resort opening and closing dates where relevant.

### 6.2 Calendar dimension

`calendar.csv`

Include:

- Date.
- Year.
- Quarter.
- Month.
- Week.
- Day of week.
- Weekend indicator.
- Holiday indicator.
- School vacation indicator.
- Seasonal classification.
- Peak-period indicator.
- Special event indicator.

Holiday dates may follow an explicitly documented calendar convention. Simulated school vacations and special events must be clearly labeled.

### 6.3 Weather and environmental data

`weather_daily.csv`

Include:

- Date.
- Resort ID.
- Minimum and maximum temperature.
- Daily snowfall.
- Snow depth.
- Precipitation.
- Wind speed.
- Visibility.
- Severe weather indicator.
- Road condition indicator.
- Snowmaking suitability.
- Weather disruption severity.

Ensure seasonal patterns and weather variables are internally consistent.

Model the nonlinear effects of weather. For example, fresh snowfall can increase visitor demand, while extreme snowfall, poor road conditions, and high winds may reduce accessibility or operating capacity.

### 6.4 Visitor demand and behavior

`visitor_demand_daily.csv`

Include:

- Date.
- Resort ID.
- Potential visitor demand.
- Booked visitors.
- Actual admissions.
- Unique visitor count.
- Estimated unserved demand.
- Day visitors.
- Overnight visitors.
- Season pass holders.
- First-time visitors.
- Returning visitors.
- Group visitors.
- Customer segment.
- Transportation mode shares.
- Average visitor spending.
- Ticket revenue.
- Ancillary revenue.

Potential demand must be clearly distinguished from realized attendance.

Demand should depend on:

- Resort-specific popularity.
- Seasonality.
- Day of week.
- Holidays and events.
- Weather conditions.
- Ticket prices.
- Parking availability.
- Transportation accessibility.
- Historical growth.
- Random demand shocks.

Define which variables would realistically be observable in a production environment and which are latent quantities available only because this is a simulation.

### 6.5 Parking infrastructure

`parking_lots.csv`

Include:

- Parking lot ID.
- Resort ID.
- Parking lot type.
- Physical capacity.
- Available operating capacity.
- Distance from resort entrance.
- Covered or uncovered status.
- Reservation availability.
- Accessibility spaces.
- Daily operating cost assumptions.
- Standard parking fee.
- Premium parking fee.
- Shuttle connection.
- Expansion feasibility.

### 6.6 Parking operations

`parking_operations_hourly.parquet`

Generate hourly records during resort operating periods.

Include:

- Date and hour.
- Resort ID.
- Parking lot ID.
- Potential vehicle arrivals.
- Admitted vehicles.
- Vehicle departures.
- Beginning occupancy.
- Ending occupancy.
- Available capacity.
- Utilization rate.
- Reserved spaces.
- Reservation no-shows.
- Vehicles waiting.
- Vehicles redirected.
- Vehicles turned away.
- Estimated waiting time.
- Parking fee.
- Parking revenue.
- Temporary capacity restrictions.

Use an explicit vehicle flow and occupancy model.

The following accounting identity must always hold:

Ending occupancy = Beginning occupancy + Admitted arrivals − Departures.

Parking occupancy must never be negative or exceed available physical capacity.

Potential demand may exceed capacity, creating waiting, redirection, or rejected demand.

Ensure vehicles redirected between parking lots are not counted twice as unique resort arrivals.

Include realistic morning arrival peaks, afternoon departure patterns, weekend congestion, and multi-day parking behavior where relevant.

### 6.7 Transportation and shuttle operations

`transportation_daily.csv`

Include:

- Resort ID.
- Date.
- Route ID.
- Shuttle capacity.
- Available vehicles.
- Operating hours.
- Number of trips.
- Passenger demand.
- Passengers transported.
- Average vehicle occupancy.
- Average waiting time.
- Fuel or energy consumption.
- Labor cost.
- Maintenance cost.
- Total operating cost.
- Service disruptions.

Ensure vehicle capacities, passenger volumes, trip frequencies, and costs are logically connected.

### 6.8 Workforce operations

`workforce_daily.csv`

Include:

- Date.
- Resort ID.
- Department.
- Scheduled employees.
- Actual employees.
- Required labor hours.
- Scheduled labor hours.
- Actual labor hours.
- Regular hours.
- Overtime hours.
- Absenteeism.
- Hourly wage.
- Overtime premium.
- Labor cost.
- Productivity indicators.

Departments should include:

- Parking operations.
- Transportation.
- Lift operations.
- Snowmaking.
- Grooming.
- Guest services.
- Maintenance.

Model workforce demand as a function of visitor volumes, service requirements, minimum staffing levels, and operating conditions.

### 6.9 Mountain operations

`mountain_operations_daily.csv`

Include:

- Resort ID.
- Date.
- Available lifts.
- Operating lifts.
- Lift operating hours.
- Lift throughput.
- Lift utilization.
- Lift downtime.
- Average lift waiting time.
- Grooming equipment availability.
- Grooming hours.
- Groomed terrain.
- Snowmaking hours.
- Artificial snow production.
- Energy consumption.
- Water consumption.
- Equipment maintenance costs.
- Operational disruptions.

Model snowmaking requirements using natural snowfall, snow coverage targets, temperature suitability, and operating schedules.

### 6.10 Customer experience

`guest_experience_daily.csv`

Include:

- Date.
- Resort ID.
- Survey response count.
- Customer satisfaction score.
- Net Promoter Score.
- Parking satisfaction.
- Transportation satisfaction.
- Lift experience satisfaction.
- Average reported waiting time.
- Complaint volume.
- Complaint categories.
- Estimated repeat-visit intention.

Customer experience should depend on congestion, service quality, weather disruptions, staffing adequacy, and operational performance.

Do not present these relationships as empirically established causal effects. They are simulation assumptions.

### 6.11 Financial performance

`financial_performance_monthly.csv`

Include:

- Resort ID.
- Month.
- Ticket revenue.
- Season pass revenue allocation.
- Parking revenue.
- Transportation revenue.
- Food and beverage revenue.
- Rental revenue.
- Other ancillary revenue.
- Labor expenses.
- Energy expenses.
- Fuel expenses.
- Maintenance expenses.
- Transportation expenses.
- Parking operating expenses.
- Other operating expenses.
- Total revenue.
- Total operating expenses.
- Operating contribution.
- Operating margin.
- Budgeted revenue.
- Budgeted expenses.
- Revenue variance.
- Expense variance.

Define a consistent accounting treatment for revenue recognition, shared costs, and allocations.

Financial datasets must reconcile with the underlying operational datasets.

Avoid double-counting revenue or expenses across categories.

### 6.12 Capital investment opportunities

`capital_investment_options.csv`

Generate a realistic portfolio of hypothetical investments, including:

- Parking lot expansion.
- Parking reservation system.
- Dynamic parking pricing system.
- Additional shuttle vehicles.
- Shuttle route optimization.
- Smart parking occupancy sensors.
- Remote parking facilities.
- Lift modernization.
- Automated snowmaking controls.
- Energy-efficient equipment.
- Workforce scheduling automation.
- Centralized operational reporting system.

Include:

- Investment ID.
- Resort ID.
- Investment category.
- Initial capital expenditure.
- Implementation period.
- Expected useful life.
- Incremental annual operating expenses.
- Potential operational benefits.
- Expected adoption rate.
- Maintenance requirements.
- Replacement cost assumptions.
- Residual value.
- Investment risk factors.
- Dependencies.

Do not generate predetermined financial returns that automatically make a selected investment attractive. Derive investment returns through subsequent analysis.

---

## 7. Synthetic data simulation requirements

Create a centralized assumptions configuration using YAML or JSON.

At minimum, model:

### Demand behavior

- Resort-specific baseline demand.
- Weekday and weekend patterns.
- Seasonal demand.
- Holiday demand multipliers.
- Weather effects.
- Price sensitivity.
- Long-term demand growth.
- Customer segment differences.
- Exceptional demand events.

### Capacity behavior

- Parking capacity restrictions.
- Occupancy accumulation and turnover.
- Lift throughput constraints.
- Shuttle passenger capacity.
- Equipment downtime.
- Staffing-related service restrictions.

### Operational dependencies

- Visitor arrivals influencing vehicle arrivals.
- Transportation mode influencing parking requirements.
- Parking congestion influencing waiting and rejected demand.
- Visitor volumes influencing staffing.
- Weather influencing snowmaking, accessibility, and lift availability.
- Equipment failures influencing operational capacity.
- Service disruptions influencing customer satisfaction.

### Financial relationships

- Demand influencing ticket and ancillary revenue.
- Parking fees and admitted vehicles determining parking revenue.
- Staffing and wage rates determining labor costs.
- Equipment usage influencing maintenance and energy costs.
- Transportation operations determining fuel and shuttle costs.
- Unserved demand potentially creating lost revenue, subject to realistic assumptions about guest substitution and abandonment.

### Uncertainty and exceptional events

Include:

- Abnormally warm winters.
- Extreme snowfall.
- Road closures.
- Equipment failures.
- Unplanned staffing shortages.
- Energy price increases.
- Wage inflation.
- Demand surges.
- Weak operating seasons.

Simulate correlated events and variables where appropriate.

The generated data must contain enough variability to support meaningful analytical conclusions without artificially guaranteeing the success of any strategy.

Document every major simulation assumption, its unit, plausible range, and rationale.

Create `docs/synthetic_data_methodology.md` and `docs/assumptions_register.md`.

---

## 8. Data validation and quality assurance

Implement automated validation checks covering:

- Primary key uniqueness.
- Referential integrity.
- Missing values.
- Valid data types.
- Duplicate records.
- Date coverage.
- Nonnegative physical quantities.
- Valid percentage ranges.
- Parking occupancy accounting.
- Vehicle flow reconciliation.
- Transportation passenger capacity.
- Labor hour consistency.
- Revenue and expense reconciliation.
- Financial aggregation accuracy.
- Customer segment reconciliation.
- Operational capacity constraints.
- Consistency across daily, hourly, and monthly datasets.

Distinguish genuine operational anomalies from invalid data.

Produce a data quality report containing:

- Total record counts.
- Validation checks performed.
- Validation pass and failure counts.
- Missing value statistics.
- Schema validation results.
- Reconciliation results.
- Dataset generation summary.

The project must not be considered complete until all critical validation checks pass.

---

# PART II — OPERATIONAL ANALYTICS

## 9. Exploratory data analysis

Perform comprehensive exploratory analysis across the enterprise portfolio.

Analyze:

- Historical visitor demand.
- Seasonal and weekly patterns.
- Year-over-year growth.
- Peak and off-peak performance.
- Resort-level variation.
- Weather and demand relationships.
- Parking demand and utilization.
- Customer transportation preferences.
- Labor productivity.
- Equipment utilization.
- Revenue and operating margin.
- Guest satisfaction.
- Operational disruptions.
- Cost drivers.

Use meaningful visualizations rather than decorative charts.

For every major analysis, explain:

1. What happened?
2. Why might it have happened?
3. What business impact does it have?
4. What should leadership investigate or do next?

Include appropriate caveats distinguishing simulated relationships, observed associations, and causal conclusions.

---

## 10. Standardized performance measurement

Develop an enterprise-wide KPI framework.

Organize metrics into the following categories:

### Demand and commercial performance

- Total visitor demand.
- Realized attendance.
- Year-over-year visitor growth.
- Demand realization rate.
- Revenue per visitor.
- Average ancillary spending.
- Estimated unserved demand.

### Parking and transportation

- Average parking utilization.
- Peak parking utilization.
- Capacity exceedance frequency.
- Vehicle rejection rate.
- Average parking waiting time.
- Revenue per available parking space.
- Parking contribution per available space.
- Reservation utilization.
- Shuttle passenger load factor.
- Transportation cost per passenger.

### Workforce and productivity

- Labor cost per visitor.
- Visitors served per labor hour.
- Workforce utilization.
- Staffing adequacy.
- Overtime rate.
- Labor budget variance.

### Mountain operations

- Lift utilization.
- Equipment availability.
- Operational downtime.
- Energy consumption per visitor.
- Snowmaking cost.
- Grooming productivity.
- Maintenance cost per operating hour.

### Customer experience

- Customer satisfaction.
- Net Promoter Score.
- Complaint rate per 1,000 visitors.
- Average waiting time.
- Service reliability.
- Repeat-visit intention.

### Financial performance

- Total revenue.
- Operating expenses.
- Operating contribution.
- Operating margin.
- Budget variance.
- Cost per visitor.
- Revenue per operating day.

### Capital investment performance

- NPV.
- IRR.
- ROI.
- Payback period.
- Benefit-cost ratio.
- Incremental operating cash flow.

Create a KPI dictionary specifying:

- Metric name.
- Business purpose.
- Definition.
- Calculation formula.
- Unit.
- Source dataset.
- Aggregation methodology.
- Reporting frequency.
- Responsible stakeholder.
- Illustrative performance thresholds.
- Interpretation limitations.

Ensure portfolio-level ratios are calculated using appropriate weighted denominators rather than simply averaging resort-level percentages.

Save the dictionary as `docs/kpi_dictionary.md` and `data/reference/kpi_dictionary.csv`.

---

## 11. Resort benchmarking

Develop a standardized benchmarking methodology to compare the six resorts.

Compare:

- Revenue efficiency.
- Operating margin.
- Labor productivity.
- Parking performance.
- Transportation efficiency.
- Equipment utilization.
- Guest satisfaction.
- Operational reliability.

Account for differences in resort size, operating days, capacity, climate, and customer profiles.

Do not simply rank resorts by absolute revenue or visitor volumes.

Create normalized measures, peer-group comparisons, and clearly documented scoring methodologies.

Identify:

- High-performing locations.
- Underperforming locations.
- Potential best practices.
- Structural constraints.
- Operational inefficiencies.
- Opportunities for enterprise-wide standardization.

Produce a resort benchmarking scorecard and corresponding management recommendations.

---

# PART III — DEMAND FORECASTING AND CAPACITY PLANNING

## 12. Demand forecasting

Develop a forecasting framework for:

- Daily visitor demand.
- Daily vehicle demand.
- Peak hourly parking demand.
- Transportation passenger demand.
- Workforce requirements.

Compare appropriate forecasting approaches, including:

- Seasonal naive baseline.
- Moving average or exponential smoothing.
- SARIMAX or another interpretable time-series model.
- Gradient boosting regression where justified.

Do not prioritize model complexity over business usefulness.

Include relevant features:

- Historical demand.
- Lagged observations.
- Rolling averages.
- Day of week.
- Month and season.
- Holiday indicators.
- Weather forecasts or simulated weather assumptions.
- Special events.
- Pricing.
- Resort characteristics.

### Evaluation methodology

Use chronological data splitting.

For example:

- Training: 2021–2023.
- Validation: 2024.
- Final holdout testing: 2025.

Use rolling-origin validation where appropriate.

Prevent future information from leaking into training features.

Do not use realized future weather, future occupancy, or latent simulator variables as production forecasting inputs.

Distinguish forecasting potential demand from forecasting realized attendance.

If latent demand is used as a synthetic evaluation target, disclose that it would not ordinarily be directly observable.

Evaluate models using:

- MAE.
- RMSE.
- WAPE.
- Forecast bias.
- Peak-period forecasting error.
- Capacity exceedance prediction accuracy.

Generate prediction intervals or demand scenarios representing uncertainty.

Choose a final forecasting approach based on accuracy, interpretability, operational usefulness, and implementation complexity.

Clearly disclose that forecasting performance measures reflect a simulated environment and do not demonstrate validated real-world forecasting accuracy.

---

## 13. Parking capacity analysis

Perform an in-depth enterprise parking analysis.

Investigate:

- Parking occupancy profiles.
- Peak arrival and departure windows.
- Lot-level utilization.
- Weekend and holiday congestion.
- Demand exceeding physical capacity.
- Rejected and redirected vehicle demand.
- Parking turnover.
- Reservation no-shows.
- Guest waiting times.
- Parking revenue efficiency.
- Capacity-related customer dissatisfaction.
- Underutilized parking infrastructure.

Identify capacity bottlenecks at the resort, lot, and hourly levels.

Distinguish between:

- Physical capacity shortages.
- Poor allocation of existing parking capacity.
- Inefficient guest arrival patterns.
- Reservation inefficiencies.
- Transportation accessibility constraints.
- Pricing-related demand concentration.

Estimate how much congestion can be addressed without expanding physical infrastructure.

Generate visualizations including:

- Hourly occupancy heatmaps.
- Demand versus capacity charts.
- Parking utilization distributions.
- Peak-period congestion profiles.
- Lot-level performance comparisons.
- Estimated unserved demand.
- Seasonal capacity requirements.

Produce a dedicated parking operations assessment.

---

## 14. Parking strategy evaluation

Develop and evaluate the following alternative strategies.

### Scenario A — Business as usual

Maintain existing parking infrastructure, pricing, and transportation operations.

### Scenario B — Physical parking expansion

Increase parking capacity at selected constrained resorts.

Include capital expenditure, maintenance, construction timing, and incremental operating expenses.

### Scenario C — Advance parking reservations

Introduce reservations for peak operating periods.

Model reservation adoption, no-shows, capacity allocation, cancellation behavior, and arrival smoothing.

### Scenario D — Dynamic parking pricing

Introduce peak-period parking prices.

Model:

- Demand elasticity.
- Transportation mode substitution.
- Revenue implications.
- Potential guest satisfaction impacts.
- Affordability and accessibility considerations.

### Scenario E — Expanded shuttle transportation

Expand shuttle fleet capacity, frequency, and remote parking access.

Include vehicle investment, labor costs, fuel or energy expenses, and utilization requirements.

### Scenario F — Smart parking allocation

Introduce real-time parking availability reporting, occupancy sensors, and improved lot allocation.

Model the reduction of search time, inefficient routing, and avoidable congestion.

### Scenario G — Integrated strategy

Evaluate combinations of reservations, shuttle expansion, smart parking allocation, and targeted physical capacity expansion.

Account for overlapping benefits and dependencies. Combined benefits must not simply be the sum of individual scenarios.

### Required comparison metrics

For each scenario, estimate:

- Parking utilization.
- Peak congestion.
- Vehicles served.
- Vehicles turned away.
- Guest waiting time.
- Shuttle demand.
- Customer experience.
- Capital expenditure.
- Incremental operating costs.
- Incremental revenue.
- Annual net cash flow.
- NPV.
- IRR.
- ROI.
- Payback period.
- Implementation complexity.
- Operational risk.

Use a consistent baseline and shared demand assumptions across scenarios.

Where stochastic simulation is used, apply common random seeds or common random numbers to improve comparability.

Do not force a predetermined winning strategy.

---

## 15. Workforce and resource optimization

Analyze workforce efficiency across resorts and operating departments.

Evaluate:

- Staffing levels versus demand.
- Overtime patterns.
- Staffing shortages.
- Excess labor capacity.
- Labor cost per visitor.
- Productivity variation.
- Department-level staffing requirements.
- Seasonal workforce allocation.

Develop a demand-driven workforce planning model.

Compare:

1. Existing scheduling practices.
2. Forecast-driven staffing.
3. Flexible labor allocation.
4. Cross-trained workforce allocation.

Include realistic minimum staffing requirements, employee availability, labor constraints, overtime limits, and service-quality requirements.

Use linear programming or mixed-integer optimization only when justified.

Optimization should never recommend infeasible staffing levels or disregard operational safety requirements.

Quantify projected:

- Labor cost changes.
- Overtime reduction.
- Staffing adequacy.
- Service coverage.
- Workforce utilization.

---

## 16. Mountain operations efficiency

Evaluate operational performance across lifts, snowmaking, grooming, and equipment maintenance.

Investigate:

- Lift demand versus throughput.
- Equipment utilization and availability.
- Energy consumption.
- Maintenance expenditure.
- Weather-related disruptions.
- Snowmaking efficiency.
- Grooming resource requirements.

Identify opportunities such as:

- Better equipment scheduling.
- Forecast-driven operating schedules.
- Preventive maintenance prioritization.
- Energy consumption optimization.
- Improved alignment between operating capacity and visitor demand.

Treat minimum operational and safety requirements as hard constraints.

Keep this section focused on operational analysis rather than developing detailed engineering systems.

---

# PART IV — FINANCIAL MODELING AND INVESTMENT ANALYSIS

## 17. Integrated financial model

Create a professional, formula-driven Excel workbook named:

`financial_models/operational_investment_model.xlsx`

The workbook must be a functioning financial decision-support model, not a collection of static Python-generated tables.

Use Python with openpyxl or XlsxWriter to create the workbook.

Include the following worksheets:

| Worksheet | Purpose |
|---|---|
| Instructions | Workbook navigation and operating instructions |
| Assumptions | Editable enterprise and financial assumptions |
| Historical Financials | Historical operating performance |
| Operating Drivers | Demand, capacity, staffing, and cost drivers |
| Demand Forecast | Future demand projections |
| Baseline Forecast | Business-as-usual financial projections |
| Parking Economics | Parking revenue and operating economics |
| Workforce Economics | Labor cost and optimization economics |
| Capital Investments | Investment assumptions and capital schedules |
| Scenario Analysis | Alternative strategy comparison |
| Incremental Cash Flows | Investment-specific cash flow calculations |
| Investment Evaluation | NPV, IRR, ROI, and payback |
| Sensitivity Analysis | Changes in key business assumptions |
| Capital Allocation | Portfolio-level investment prioritization |
| Executive Summary | Key financial results and recommendations |
| Model Checks | Reconciliation and formula validation |

### Financial modeling requirements

Include:

- Five-year operating forecasts.
- Revenue growth assumptions.
- Expense inflation.
- Labor cost inflation.
- Energy price assumptions.
- Capital expenditure schedules.
- Implementation timing.
- Maintenance costs.
- Incremental operating expenses.
- Incremental revenue.
- Adoption and ramp-up assumptions.
- Cost savings.
- Discount rates.
- Residual values where justified.
- Annual cash flows.
- Cumulative cash flows.

Use a longer investment appraisal horizon where appropriate for long-lived infrastructure. Clearly distinguish the five-year operating forecast from any extended investment cash flow horizon.

### Investment appraisal

Calculate:

- Net Present Value.
- Internal Rate of Return.
- Return on Investment.
- Simple payback period.
- Discounted payback period.
- Benefit-cost ratio.
- Break-even utilization.
- Break-even demand.

Define each metric explicitly.

Use incremental cash flows relative to the business-as-usual scenario.

Avoid:

- Counting sunk costs as future incremental costs.
- Double-counting operational savings.
- Treating transferred revenue as new enterprise revenue.
- Mixing accounting depreciation with cash expenditure.
- Assuming every rejected parking customer represents a lost resort visitor.
- Mixing real and nominal cash flows or discount rates.
- Including speculative benefits as guaranteed cash flows.

Select and document either a pre-tax or after-tax modeling approach. If using after-tax cash flows, account for relevant depreciation, taxes, and tax effects consistently.

Handle scenarios in which IRR does not exist or is not economically meaningful.

### Excel standards

- Clearly distinguish inputs, formulas, and linked values.
- Use consistent financial formatting.
- Include editable assumptions and scenario controls.
- Use actual spreadsheet formulas wherever practical.
- Include clearly labeled units and periods.
- Apply conditional formatting where useful.
- Include charts and investment comparison tables.
- Avoid unnecessary complexity.
- Protect or visually distinguish important formula cells.
- Provide clear model navigation.
- Include validation checks and warnings.

Independently reproduce the major financial calculations using Python.

Reconcile Excel outputs against the Python calculations.

If the execution environment cannot recalculate Excel formulas, disclose this limitation, set appropriate workbook recalculation settings, and do not claim that spreadsheet formula outputs were independently executed.

---

## 18. Scenario and sensitivity analysis

Develop enterprise-wide financial scenarios:

### Base case

Expected demand growth, operating costs, adoption rates, and weather conditions.

### Upside case

Stronger visitor growth, higher adoption, favorable operating conditions, and improved utilization.

### Downside case

Weaker demand, unfavorable weather, higher costs, and slower adoption.

### Severe stress case

Multiple adverse conditions occurring simultaneously.

Perform sensitivity analysis for:

- Visitor demand growth.
- Parking price elasticity.
- Capital expenditure overruns.
- Labor inflation.
- Energy price inflation.
- Shuttle adoption.
- Reservation adoption.
- Cost savings realization.
- Discount rate.
- Implementation delays.

Include:

- One-variable sensitivity tables.
- Two-variable sensitivity tables.
- Break-even analysis.
- Tornado charts.
- Scenario comparison charts.

Where appropriate, perform Monte Carlo simulation using explicitly documented probability distributions and correlations.

Report:

- Distribution of NPV.
- Median projected NPV.
- Probability of negative NPV.
- Downside percentile outcomes.
- Key financial risk drivers.

Do not describe simulated probabilities as empirically calibrated investment risk estimates.

Evaluate whether recommended investments remain attractive under alternative assumptions.

---

## 19. Capital allocation strategy

Create a capital investment prioritization framework across the resort portfolio.

Assume the enterprise has a configurable, constrained capital budget.

Evaluate competing investments based on:

- Net Present Value.
- Financial return.
- Operational efficiency.
- Customer experience.
- Implementation feasibility.
- Strategic relevance.
- Investment risk.
- Capacity improvement.
- Environmental impact where measurable.

Develop a transparent investment scoring methodology.

Use constrained portfolio optimization where appropriate to identify investment combinations that maximize the selected business objective while respecting:

- Capital budget.
- Mutually exclusive investments.
- Investment dependencies.
- Implementation capacity.
- Minimum service requirements.

Compare financially optimal investments with strategically balanced alternatives.

Conduct sensitivity analysis on scoring weights and capital budget assumptions.

Provide a recommended capital allocation plan and explain its trade-offs.

---

# PART V — BUSINESS INTELLIGENCE AND REPORTING

## 20. Dashboard and reporting deliverables

Create standardized reporting datasets and dashboard visualizations suitable for executive and operational audiences.

Develop five reporting views.

### Executive performance overview

- Total revenue.
- Operating contribution.
- Operating margin.
- Visitor growth.
- Cost per visitor.
- Customer satisfaction.
- Portfolio performance comparisons.
- Strategic initiative status.

### Parking and transportation performance

- Parking demand.
- Available capacity.
- Peak utilization.
- Rejected demand.
- Waiting times.
- Parking revenue.
- Shuttle efficiency.
- Congestion hotspots.

### Demand and capacity planning

- Historical demand.
- Forecast demand.
- Forecast uncertainty.
- Capacity shortfalls.
- Seasonal patterns.
- Future infrastructure requirements.

### Workforce and operational efficiency

- Labor productivity.
- Staffing utilization.
- Overtime costs.
- Equipment availability.
- Operational downtime.
- Energy efficiency.

### Financial and capital planning

- Revenue and expense forecasts.
- Budget variances.
- Scenario comparisons.
- Investment returns.
- Capital allocation.
- Financial risk exposure.

Create reusable analytical datasets for Power BI or Tableau.

Include:

- Fact and dimension tables.
- Recommended relationships.
- SQL reporting views.
- KPI definitions.
- Sample DAX measures.
- Dashboard layout documentation.
- Report-building instructions.

Use Python to generate actual static dashboard views or a self-contained HTML reporting dashboard so reviewers can inspect the results directly from GitHub or a local browser.

An optional lightweight Streamlit application is acceptable, but it must not distract from the core analysis.

Do not claim to have generated a native Power BI PBIX file unless the environment actually supports creating and validating one.

---

# PART VI — TECHNOLOGY AND AUTOMATION OPPORTUNITIES

## 21. Technology evaluation

Identify and evaluate realistic opportunities involving:

- Automated operational reporting.
- Demand forecasting.
- Workforce scheduling optimization.
- Smart parking sensors.
- Reservation technology.
- Real-time capacity monitoring.
- Predictive maintenance.
- AI-assisted operational decision support.
- Automated anomaly detection.

For each technology, document:

- Business problem.
- Proposed solution.
- Expected business value.
- Required data.
- Implementation effort.
- Capital and operating costs.
- Integration requirements.
- Adoption considerations.
- Operational risks.
- Success metrics.
- Implementation timeline.

Develop a technology prioritization matrix based on business value, implementation feasibility, investment requirements, and organizational readiness.

Distinguish technologies actually implemented in the portfolio project from those merely evaluated or proposed.

Do not build AI agents, complex distributed systems, or unnecessary infrastructure simply to demonstrate technical sophistication.

---

# PART VII — EXECUTIVE RECOMMENDATIONS

## 22. Detailed management consulting report

Generate a comprehensive, professionally structured report named:

`reports/operational_intelligence_report.md`

Also generate an equivalent PDF report if the execution environment supports reliable PDF creation.

Target approximately 25–40 well-developed pages when rendered, excluding extensive technical appendices.

Structure the report as follows:

### Executive summary

- Business context.
- Key findings.
- Major operational risks.
- Financial opportunities.
- Recommended strategies.
- Projected business impact.
- Critical decisions required from leadership.

### Enterprise operating environment

- Fictional company overview.
- Resort portfolio.
- Operating model.
- Revenue and cost structure.
- Business challenges.

### Analytical methodology

- Synthetic data methodology.
- Assumptions.
- Data validation.
- Analytical techniques.
- Forecasting approach.
- Financial modeling methodology.
- Limitations.

### Historical operational performance

- Visitor demand.
- Resort benchmarking.
- Revenue performance.
- Operating efficiency.
- Customer experience.

### Demand forecasting

- Forecasting methodology.
- Model comparisons.
- Evaluation results.
- Projected demand.
- Forecast uncertainty.

### Parking and transportation analysis

- Infrastructure performance.
- Capacity bottlenecks.
- Congestion drivers.
- Transportation alternatives.
- Strategy evaluation.

### Workforce and mountain operations

- Workforce efficiency.
- Resource requirements.
- Equipment performance.
- Optimization opportunities.

### Financial and investment analysis

- Baseline financial forecast.
- Investment alternatives.
- Incremental cash flows.
- Capital allocation.
- Scenario analysis.
- Sensitivity analysis.
- Risk assessment.

### Strategic recommendations

For each recommendation, provide:

- Business problem.
- Supporting analytical evidence.
- Proposed action.
- Projected financial impact.
- Projected operational impact.
- Customer experience implications.
- Implementation requirements.
- Risks and dependencies.
- Success measures.

### Implementation roadmap

Organize recommendations into:

- Immediate actions: 0–3 months.
- Near-term initiatives: 3–12 months.
- Medium-term initiatives: 1–3 years.
- Long-term investments: 3–5 years.

Identify proposed owners, milestones, dependencies, investment requirements, and monitoring measures.

### Limitations and next steps

Explain:

- Synthetic nature of the data.
- Dependence on simulation assumptions.
- Absence of real-world validation.
- Forecasting limitations.
- Uncertainty in financial estimates.
- Potential omitted operational factors.
- Additional data required before real-world implementation.

### Appendices

Include:

- Detailed analytical results.
- KPI dictionary.
- Model parameters.
- Financial formulas.
- Assumptions register.
- Data dictionary.
- Validation results.

Every numerical claim in the report must be traceable to an actual generated dataset or analytical output.

Do not manually invent headline findings.

---

## 23. Executive presentation

Create a concise, leadership-oriented presentation containing approximately 12–15 slides.

Generate a PowerPoint file if supported, along with a Markdown outline.

Suggested structure:

1. Executive summary.
2. Enterprise portfolio and business challenges.
3. Historical operating performance.
4. Resort benchmarking.
5. Visitor demand forecast.
6. Parking capacity bottlenecks.
7. Parking strategy comparison.
8. Workforce and resource efficiency.
9. Financial investment analysis.
10. Sensitivity and downside risks.
11. Recommended capital allocation.
12. Strategic recommendations.
13. Implementation roadmap.
14. Expected outcomes and success metrics.
15. Assumptions and limitations.

The presentation should communicate findings to senior executives without requiring technical knowledge.

Use concise headlines, meaningful visualizations, and action-oriented recommendations.

Every slide should communicate a clear business takeaway.

---

# PART VIII — TECHNICAL IMPLEMENTATION

## 24. Technology stack

Use a practical, reproducible technology stack.

### Core technologies

- Python.
- SQL.
- pandas or Polars.
- NumPy.
- DuckDB.
- SciPy.
- scikit-learn.
- statsmodels.
- Matplotlib.
- Plotly.
- openpyxl or XlsxWriter.
- Jupyter Notebook.
- pytest.

### Optional technologies

- PuLP or another optimization library.
- Streamlit.
- python-pptx.
- Markdown-to-PDF tooling.

Use local execution.

Do not require paid APIs, cloud infrastructure, external databases, or proprietary software to reproduce the core analyses.

---

## 25. Repository structure

Create a clean GitHub repository following this structure:

```text
operational-intelligence-capacity-planning/
│
├── README.md
├── LICENSE
├── requirements.txt
├── pyproject.toml
├── Makefile
├── .gitignore
│
├── config/
│   ├── resorts.yaml
│   ├── simulation.yaml
│   ├── financial_assumptions.yaml
│   └── scenarios.yaml
│
├── data/
│   ├── raw/
│   ├── processed/
│   ├── reference/
│   └── sample/
│
├── src/
│   ├── data_generation/
│   │   ├── generate_resorts.py
│   │   ├── generate_weather.py
│   │   ├── generate_demand.py
│   │   ├── generate_parking.py
│   │   ├── generate_transportation.py
│   │   ├── generate_workforce.py
│   │   ├── generate_mountain_operations.py
│   │   ├── generate_guest_experience.py
│   │   └── generate_financials.py
│   │
│   ├── data_validation/
│   ├── preprocessing/
│   ├── forecasting/
│   ├── operational_analytics/
│   ├── capacity_planning/
│   ├── optimization/
│   ├── financial_modeling/
│   ├── scenario_analysis/
│   ├── visualization/
│   └── reporting/
│
├── sql/
│   ├── schema.sql
│   ├── analytical_views.sql
│   ├── parking_analysis.sql
│   ├── workforce_analysis.sql
│   └── executive_metrics.sql
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_operational_performance.ipynb
│   ├── 03_demand_forecasting.ipynb
│   ├── 04_parking_capacity_analysis.ipynb
│   ├── 05_workforce_optimization.ipynb
│   ├── 06_financial_analysis.ipynb
│   ├── 07_scenario_analysis.ipynb
│   └── 08_capital_allocation.ipynb
│
├── financial_models/
│   └── operational_investment_model.xlsx
│
├── dashboards/
│   ├── executive_dashboard.html
│   ├── parking_dashboard.html
│   ├── dashboard_specifications.md
│   ├── powerbi_model.md
│   └── dax_measures.md
│
├── reports/
│   ├── operational_intelligence_report.md
│   ├── operational_intelligence_report.pdf
│   ├── executive_summary.md
│   ├── executive_presentation.pptx
│   ├── presentation_outline.md
│   ├── implementation_roadmap.md
│   └── figures/
│
├── outputs/
│   ├── forecasts/
│   ├── metrics/
│   ├── scenarios/
│   ├── optimization/
│   └── financials/
│
├── docs/
│   ├── business_problem_definition.md
│   ├── synthetic_data_methodology.md
│   ├── data_dictionary.md
│   ├── assumptions_register.md
│   ├── kpi_dictionary.md
│   ├── forecasting_methodology.md
│   ├── financial_model_methodology.md
│   ├── data_quality_report.md
│   └── limitations.md
│
├── tests/
│   ├── test_data_generation.py
│   ├── test_data_quality.py
│   ├── test_capacity_constraints.py
│   ├── test_forecasting.py
│   ├── test_financial_calculations.py
│   └── test_scenario_analysis.py
│
└── scripts/
    ├── generate_data.py
    ├── validate_data.py
    ├── run_analysis.py
    ├── generate_financial_model.py
    ├── generate_reports.py
    └── run_all.py
```

Adapt the structure where necessary to improve maintainability.

Do not create unnecessary empty modules or placeholder files merely to match the proposed directory tree.

---

## 26. Reproducibility and engineering standards

Implement:

- Deterministic data generation.
- Configurable simulation assumptions.
- Modular Python code.
- Type hints where practical.
- Meaningful function and variable names.
- Centralized financial calculations.
- Logging.
- Error handling.
- Automated tests.
- Documented dependencies.
- Consistent relative file paths.
- Reproducible analytical notebooks.
- Clear separation of source data, processed data, analysis, and reporting.

Provide a quick demonstration mode using a smaller dataset.

Provide a full execution mode generating all historical data and deliverables.

A reviewer should be able to execute the project with commands similar to:

```bash
python -m venv .venv
pip install -r requirements.txt
python scripts/run_all.py
pytest
```

Ensure the actual documented commands work in the project environment.

The main execution script should:

1. Generate synthetic datasets.
2. Validate the generated data.
3. Prepare analytical datasets.
4. Create the DuckDB analytical database.
5. Calculate operational KPIs.
6. Train and evaluate forecasting models.
7. Perform capacity analysis.
8. Perform workforce optimization.
9. Evaluate operational scenarios.
10. Generate financial projections.
11. Evaluate capital investments.
12. Generate the Excel financial model.
13. Generate charts and dashboards.
14. Generate executive reports.
15. Execute final output validation.

Store run metadata including:

- Execution timestamp.
- Random seed.
- Configuration version.
- Dataset sizes.
- Model evaluation results.
- Test results.
- Generated artifact paths.

Do not commit unnecessarily large generated datasets to GitHub.

Include representative sample datasets and reproducible generation scripts. Document which generated outputs should be excluded through `.gitignore` or distributed separately.

---

# PART IX — QUALITY ASSURANCE

## 27. Analytical and financial validation

Perform a final comprehensive validation of the project.

Check that:

- All critical data quality tests pass.
- Forecasting features do not contain future information.
- Training and test datasets are separated chronologically.
- Forecast evaluation metrics are correctly calculated.
- Parking occupancy and vehicle flows reconcile.
- Physical infrastructure constraints are respected.
- Workforce recommendations satisfy operational requirements.
- Scenario comparisons use a consistent baseline.
- Financial cash flows reconcile.
- Excel and Python financial calculations agree where verifiable.
- Investment returns are calculated correctly.
- Combined strategies do not double-count benefits.
- Executive recommendations are supported by generated results.
- Report figures match the underlying outputs.
- All visualizations have clear units and labels.
- Documentation accurately reflects the implementation.

Test relevant edge cases, including:

- Zero demand.
- Full parking capacity.
- Zero capital investment.
- Negative cash flows.
- Investments without a valid IRR.
- Investments that never achieve payback.
- Extreme operating costs.
- Missing forecast inputs.
- Closed resort operating periods.

Include an explicit list of limitations and unresolved issues.

Do not fabricate test results or claim that validation has passed unless the checks have actually been executed.

---

# PART X — PORTFOLIO PRESENTATION

## 28. GitHub README

Create a polished, business-oriented README.

The README should communicate the value of the project before explaining the technology.

Include:

1. Project title and overview.
2. Executive business problem.
3. Fictional enterprise portfolio.
4. Key business questions.
5. Analytical framework.
6. Actual findings generated by the analysis.
7. Operational recommendations.
8. Financial investment comparison.
9. Dashboard previews.
10. Key visualizations.
11. Project methodology.
12. Dataset overview.
13. Technology stack.
14. Repository structure.
15. Installation and execution instructions.
16. Available deliverables.
17. Assumptions and limitations.
18. Synthetic data disclosure.

Include prominently:

> This project is an independent operational analytics and capacity planning case study involving a fictional multi-location mountain resort enterprise. All operational and financial data are synthetically generated using documented assumptions, business relationships, and capacity constraints. The project demonstrates analytical methodology and decision-support capabilities and does not represent the actual operations or financial performance of any organization.

All performance improvements and financial benefits must be described as projected, estimated, simulated, or modeled.

Never present them as realized business outcomes.

Avoid excessive AI-generated promotional language.

The README should be credible to a recruiter, operations executive, financial analyst, data scientist, and technical reviewer.

---

## 29. Final deliverables

The completed project must contain:

- Fully functional synthetic data generator.
- Reproducible historical operational datasets.
- Data quality and validation framework.
- Documented assumptions and data dictionary.
- Enterprise KPI framework.
- SQL analytical queries.
- Executed Jupyter notebooks.
- Demand forecasting models and evaluation results.
- Parking capacity assessment.
- Transportation strategy evaluation.
- Workforce optimization model.
- Financial forecasting model.
- Formula-driven Excel investment model.
- Scenario and sensitivity analysis.
- Capital allocation recommendations.
- Dashboard visualizations.
- Executive presentation.
- Comprehensive management consulting report.
- Implementation roadmap.
- Automated tests.
- GitHub-ready README.

The project should provide a coherent chain of evidence:

Business question → Data → Analytical methodology → Findings → Financial implications → Recommendations → Implementation strategy.

---

## 30. Execution instructions

Work through the project in the following order:

### Phase 1 — Business and simulation design

Define the fictional enterprise, business problems, assumptions, data architecture, and simulation methodology.

### Phase 2 — Data generation and validation

Implement and execute the synthetic data generation framework. Validate all critical relationships.

### Phase 3 — Operational analysis

Calculate KPIs, perform historical analysis, benchmark resorts, and identify operational constraints.

### Phase 4 — Forecasting and optimization

Develop forecasting models, evaluate capacity requirements, and perform workforce and resource optimization.

### Phase 5 — Financial analysis

Evaluate operational alternatives, financial projections, investment returns, sensitivity, and capital allocation.

### Phase 6 — Reporting

Generate the financial workbook, charts, dashboards, consulting report, and executive presentation using actual analytical results.

### Phase 7 — Final validation

Execute the complete workflow, run automated tests, reconcile results, and verify all deliverables.

Maintain a project execution checklist and update it as implementation progresses.

Make reasonable, documented assumptions when information is unspecified. Prioritize a complete and coherent implementation over unnecessary sophistication.

If environment limitations prevent the creation of a particular artifact, produce the closest functional alternative and clearly document the limitation.

Do not stop after generating an implementation plan.

Do not leave critical functions unimplemented.

Do not populate final deliverables with placeholder results.

---

## 31. Final acceptance criteria

The project is complete only when:

- The end-to-end workflow executes successfully.
- All critical tests pass.
- The datasets are reproducible.
- The financial workbook is functional and documented.
- The analyses generate substantive business findings.
- Recommended strategies are supported by quantitative evidence.
- Major numerical claims can be independently traced and reproduced.
- Financial and operational trade-offs are clearly explained.
- Synthetic data limitations are prominently disclosed.
- The repository is ready for professional review.

At the end, provide a completion summary containing:

- Files created.
- Execution commands.
- Dataset sizes.
- Analytical methods used.
- Forecasting evaluation results.
- Major business findings.
- Recommended investment strategies.
- Projected financial and operational outcomes.
- Validation and testing results.
- Known limitations.
- Any remaining incomplete deliverables.

The final output should resemble a professional operational strategy and analytics engagement delivered by a multidisciplinary consulting team, not a generic educational data science project.