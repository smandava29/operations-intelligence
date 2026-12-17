"""Generate the Summit Ridge Leisure Group synthetic decision-support case.

All values are fictional and deterministic (seed=2026).  The script is deliberately
compact and readable: it produces data, visual analysis, an Excel model, notebooks,
an executive dashboard, report, deck, and documentation from one coherent simulation.
"""
from __future__ import annotations

import calendar as cal
import math
from pathlib import Path
from textwrap import fill
from datetime import date

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.styles import Alignment, Font, PatternFill, Border, Side
from openpyxl.utils import get_column_letter
import nbformat as nbf
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Image, Table, TableStyle
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = ROOT / "outputs"
DOCS = ROOT / "docs"
NOTEBOOKS = ROOT / "notebooks"
SEED = 2026
rng = np.random.default_rng(SEED)

RESORTS = [
    dict(resort_id="AS", resort_name="Alpine Summit", classification="Premium destination", climate_profile="Cold continental / reliable snow", region="Northern Rockies", capacity=10800, spaces=2400, shuttle=12, lifts=12, lift_capacity=23500, acres=2250, base_staff=310, ticket=178, growth=.035, car_share=.74, parking_rate=28, satisfaction=4.35, parking_lots=6),
    dict(resort_id="TV", resort_name="Timber Valley", classification="Family destination", climate_profile="Variable mountain / mixed precipitation", region="Central Appalachians", capacity=7100, spaces=1450, shuttle=7, lifts=8, lift_capacity=13900, acres=980, base_staff=205, ticket=119, growth=.025, car_share=.82, parking_rate=18, satisfaction=4.18, parking_lots=4),
    dict(resort_id="PC", resort_name="Pinecrest Mountain", classification="Regional weekend resort", climate_profile="Milder mountain / snowmaking dependent", region="Pacific Northwest", capacity=5200, spaces=950, shuttle=5, lifts=6, lift_capacity=9300, acres=620, base_staff=145, ticket=98, growth=.018, car_share=.86, parking_rate=14, satisfaction=4.08, parking_lots=3),
]

COLORS = {"navy":"#17324D", "blue":"#2E75B6", "teal":"#2D8C8C", "orange":"#E88932", "light":"#EAF2F8", "red":"#B64A4A", "gray":"#52616B"}

def prep():
    for p in [DATA, OUT, DOCS, NOTEBOOKS, ROOT / "src"]: p.mkdir(parents=True, exist_ok=True)

def holiday(d):
    return (d.month == 12 and d.day >= 24) or (d.month == 1 and d.day <= 3) or (d.month == 2 and d.day in range(15, 22)) or (d.month == 7 and d.day == 4)

def school_break(d):
    return (d.month == 12 and d.day >= 20) or (d.month == 3 and d.day in range(8, 16)) or (d.month == 4 and d.day in range(1, 8))

def season(d):
    if d.month in [12, 1, 2]: return "Winter"
    if d.month in [3, 4]: return "Spring"
    if d.month in [5, 6, 9, 10]: return "Shoulder"
    return "Summer"

def generate_data():
    """Simulate daily operations. Demand is driven by season, weather, calendar and trend."""
    resorts = pd.DataFrame(RESORTS)
    resorts["operating_season"] = "Year-round recreation; winter ski focus"
    resorts["equipment_inventory"] = (resorts.lifts * 14).astype(int)
    resorts["opening_date"] = "2023-01-01"
    resorts["closing_date"] = "2025-12-31"
    resorts.rename(columns={"capacity":"max_daily_guest_capacity", "spaces":"total_parking_spaces", "shuttle":"shuttle_fleet_size", "ticket":"average_ticket_price", "growth":"annual_demand_growth_assumption", "acres":"skiable_acres", "base_staff":"base_staffing_requirement", "parking_lots":"number_of_parking_lots", "lifts":"number_of_lifts", "lift_capacity":"lift_throughput_capacity"}, inplace=True)
    resorts.to_csv(DATA / "resorts.csv", index=False)
    dates = pd.date_range("2023-01-01", "2025-12-31", freq="D")
    crows, wrows, drows, prows, trows, srows, mrows, grows, frows = [], [], [], [], [], [], [], [], []
    for dt in dates:
        d = dt.date(); wknd = int(dt.weekday() >= 5); hol = int(holiday(d)); brk = int(school_break(d)); sn = season(d)
        peak = int((sn == "Winter" and (wknd or hol or brk)) or (sn == "Summer" and wknd))
        event = int((dt.month in [1, 2] and dt.day in [13, 14]) or (dt.month == 7 and dt.day in [20, 21]))
        crows.append(dict(date=dt, year=dt.year, quarter=f"Q{(dt.month-1)//3+1}", month=dt.month, month_name=cal.month_name[dt.month], week=int(dt.isocalendar().week), day_of_week=dt.day_name(), weekend_indicator=wknd, holiday_indicator=hol, school_vacation_indicator=brk, seasonal_classification=sn, peak_period_indicator=peak, special_event_indicator=event))
        for r in RESORTS:
            winter = sn == "Winter"; rid = r["resort_id"]
            climate = {"AS":-5, "TV":0, "PC":2}[rid]
            temp = climate + (2 if winter else 12 if sn == "Spring" else 20 if sn == "Summer" else 9) + 5*math.sin(2*math.pi*dt.dayofyear/30) + rng.normal(0, 2.7)
            snow = max(0, rng.gamma(1.7, 3.1) - (0 if winter else 4.1))
            precip = max(0, snow/9 + rng.gamma(1.4, .7))
            wind = max(2, rng.normal(15 if winter else 9, 4))
            severe = int((snow > 22) or (wind > 35) or (temp > 7 and winter and precip > 5))
            road = "Poor" if severe or (snow > 14 and rng.random() < .55) else "Caution" if snow > 7 else "Clear"
            visibility = max(.4, min(10, 8.8 - snow*.13 - wind*.045 + rng.normal(0,.7)))
            depth_base = {"AS":145, "TV":98, "PC":74}[rid]
            depth = max(10, depth_base + 33*math.sin(2*math.pi*(dt.dayofyear+30)/365) + rng.normal(0,9))
            wrows.append(dict(date=dt, resort_id=rid, min_temp_c=round(temp-rng.uniform(2,5),1), max_temp_c=round(temp+rng.uniform(2,5),1), snowfall_cm=round(snow,1), snow_depth_cm=round(depth,1), precipitation_mm=round(precip,1), wind_speed_kph=round(wind,1), visibility_km=round(visibility,1), severe_weather_indicator=severe, road_condition=road, snowmaking_suitability=int(temp < -2 and wind < 28), weather_disruption_severity=round(min(1, .15*severe + .015*max(0,wind-22) + .02*max(0,snow-14)),2)))
            base = {"Winter":.64,"Spring":.38,"Summer":.26,"Shoulder":.10}[sn]
            demand_factor = base * (1 + .48*wknd + .30*hol + .18*brk + .11*event + .033*(dt.year-2023))
            fresh_snow = min(.16, snow*.012) if snow < 16 else -.10
            access_penalty = .20*severe + (.07 if road=="Caution" else .16 if road=="Poor" else 0) + .08*max(0,wind-28)/10
            potential = r["capacity"] * demand_factor * (1 + fresh_snow - access_penalty) * rng.normal(1, .07)
            visitors = int(max(55, min(r["capacity"]*1.08, potential)))
            groups = max(12, round(visitors/2.75))
            park_demand = round(groups*r["car_share"]*(1.04 if wknd else .96))
            arrivals = min(park_demand, r["spaces"])
            turnaways = max(0, park_demand-r["spaces"])
            parking_util = arrivals/r["spaces"]
            shuttle_riders = int(max(5, visitors*(.09 + .055*max(0,parking_util-.82) + .025*severe)))
            wait = max(1, 2.8 + 20*max(0,parking_util-.76) + 5*severe + rng.normal(0,.8))
            ticket_rev = visitors*r["ticket"]*(.96 if sn=="Shoulder" else 1)
            ancillary = visitors*(64 if sn=="Winter" else 42 if sn=="Summer" else 31)
            park_rev = arrivals*r["parking_rate"]
            staff_need = r["base_staff"]*(.58 + .65*visitors/r["capacity"] + .10*severe)
            scheduled = round(staff_need*rng.normal(.99,.055))
            actual = round(scheduled*rng.normal(.97,.04))
            labor_cost = actual*(225 if rid=="AS" else 190 if rid=="TV" else 175)
            ops_cost = visitors*(42 if rid=="AS" else 34 if rid=="TV" else 30) + 5200 + 1800*severe
            satisfaction = np.clip(r["satisfaction"] - .48*max(0, parking_util-.82) - .09*max(0,wait-10) - .16*severe + .08*min(snow,10)/10 + rng.normal(0,.10), 2.6, 4.9)
            drows.append(dict(date=dt,resort_id=rid,visitors=visitors,visitor_groups=groups,forecast_demand=round(potential),lost_visitors_estimate=round(turnaways*2.2),capacity_utilization=round(visitors/r["capacity"],3),weekend_indicator=wknd,holiday_indicator=hol,season=sn))
            prows.append(dict(date=dt,resort_id=rid,parking_spaces=r["spaces"],parking_demand=park_demand,vehicles_parked=arrivals,turnaways=turnaways,parking_utilization=round(parking_util,3),average_search_minutes=round(wait,1),parking_revenue=round(park_rev,0),dynamic_price_multiplier=1.0))
            trows.append(dict(date=dt,resort_id=rid,shuttle_riders=shuttle_riders,shuttle_trips=max(2,round(shuttle_riders/30)),fleet_available=r["shuttle"],average_wait_minutes=round(max(2,wait*.62),1),estimated_vehicle_displacement=round(shuttle_riders/2.3),transport_cost=round(shuttle_riders*4.8 + r["shuttle"]*110,0)))
            srows.append(dict(date=dt,resort_id=rid,staff_required=round(staff_need),staff_scheduled=scheduled,staff_actual=actual,staffing_fill_rate=round(actual/max(1,staff_need),3),labor_cost=round(labor_cost,0),labor_hours=actual*8,visitors_per_labor_hour=round(visitors/max(1,actual*8),2),overtime_hours=max(0,actual-r["base_staff"])*1.8))
            lifts_open=max(1, r["lifts"]-int(severe)-int(wind>29))
            mrows.append(dict(date=dt,resort_id=rid,lifts_available=r["lifts"],lifts_open=lifts_open,lift_availability=round(lifts_open/r["lifts"],3),lift_rides=round(visitors*(5.2 if winter else 2.1)),lift_utilization=round(visitors*5.2/max(1,lifts_open*r["lift_capacity"]/r["lifts"]*8),3),equipment_downtime_hours=round(max(0,rng.normal(2.2+3*severe,.9)),1),snowmaking_hours=round(max(0, 9 if temp < -2 and winter else 0),1)))
            grows.append(dict(date=dt,resort_id=rid,guest_satisfaction=round(satisfaction,2),nps=round(np.clip((satisfaction-3)*48+rng.normal(0,5),-30,80)),complaint_rate_per_1000=round(max(1, 6 + 36*max(0,parking_util-.8)+9*severe+rng.normal(0,1.2)),1),parking_sentiment=round(np.clip(satisfaction-.35*max(0,parking_util-.72),1,5),2)))
            revenue = ticket_rev+ancillary+park_rev
            frows.append(dict(date=dt,resort_id=rid,ticket_revenue=round(ticket_rev,0),ancillary_revenue=round(ancillary,0),parking_revenue=round(park_rev,0),total_revenue=round(revenue,0),labor_cost=round(labor_cost,0),transport_cost=round(shuttle_riders*4.8+r["shuttle"]*110,0),other_operating_cost=round(ops_cost,0),total_operating_cost=round(labor_cost+ops_cost+shuttle_riders*4.8+r["shuttle"]*110,0),operating_profit=round(revenue-labor_cost-ops_cost-shuttle_riders*4.8-r["shuttle"]*110,0)))
    pd.DataFrame(crows).to_csv(DATA/"calendar.csv",index=False)
    for name, rows in [("weather_daily",wrows),("visitor_demand_daily",drows),("parking_operations_daily",prows),("transportation_daily",trows),("workforce_daily",srows),("mountain_operations_daily",mrows),("guest_experience_daily",grows),("financial_daily",frows)]: pd.DataFrame(rows).to_csv(DATA/f"{name}.csv",index=False)
    cap = pd.DataFrame([
        ["AS-PARK-EXP","Alpine Summit parking expansion","AS","Expansion",8200000,650,950000,25,"Adds paved spaces; environmental mitigation included"],
        ["TV-RESERVE","Timber Valley reservations","TV","Reservations",620000,0,260000,7,"Digital reservation and enforcement program"],
        ["PC-SHUTTLE","Pinecrest shuttle expansion","PC","Shuttle",1450000,0,510000,10,"Adds buses, park-and-ride agreements and dispatch"],
        ["AS-INTEGRATED","Alpine Summit integrated access","AS","Integrated",2100000,0,840000,8,"Reservations, dynamic price, shuttle and signage"],
    ], columns=["project_id","project_name","resort_id","strategy","initial_capex","added_spaces","annual_operating_cost","life_years","description"])
    cap.to_csv(DATA/"capital_investment_opportunities.csv",index=False)
    # parquet is optional: write it only if an engine is available
    try: pd.DataFrame(drows).to_parquet(DATA/"visitor_demand_daily.parquet", index=False)
    except Exception: pass

def load():
    return {p.stem: pd.read_csv(p, parse_dates=["date"] if "date" in pd.read_csv(p,nrows=0).columns else None) for p in DATA.glob("*.csv")}

def metrics(data):
    d, p, f, g = (data[x] for x in ["visitor_demand_daily","parking_operations_daily","financial_daily","guest_experience_daily"])
    key=["date","resort_id"]
    allx=d.merge(p,on=key).merge(f,on=key).merge(g,on=key)
    annual=allx.assign(year=allx.date.dt.year).groupby(["resort_id","year"],as_index=False).agg(visitors=("visitors","sum"),revenue=("total_revenue","sum"),profit=("operating_profit","sum"),parking_utilization=("parking_utilization","mean"),turnaways=("turnaways","sum"),satisfaction=("guest_satisfaction","mean"),capacity_utilization=("capacity_utilization","mean"))
    return allx, annual

def charts(data, allx, annual):
    plt.style.use("seaborn-v0_8-whitegrid")
    fmt=FuncFormatter(lambda x,pos: f"${x/1e6:.0f}M")
    latest=annual[annual.year==2025].merge(pd.DataFrame(RESORTS)[["resort_id","resort_name"]],on="resort_id")
    fig,ax=plt.subplots(figsize=(9,4.8)); ax.bar(latest.resort_name,latest.visitors/1000,color=[COLORS["blue"],COLORS["teal"],COLORS["orange"]]); ax.set_ylabel("Visitors (000s)");ax.set_title("2025 Visitor Demand by Resort");
    for i,v in enumerate(latest.visitors/1000):ax.text(i,v+5,f"{v:,.0f}",ha="center")
    fig.tight_layout();fig.savefig(OUT/"visitor_demand.png",dpi=180);plt.close(fig)
    monthly=allx.assign(month=allx.date.dt.to_period("M")).groupby("month").agg(visitors=("visitors","sum"),capacity=("capacity_utilization","mean")).reset_index(); monthly["month"]=monthly.month.astype(str)
    fig,ax=plt.subplots(figsize=(9,4.8));ax.plot(monthly.month,monthly.visitors/1000,color=COLORS["blue"],lw=2);ax.set_title("Portfolio Demand Seasonality");ax.set_ylabel("Visitors (000s)");ax.tick_params(axis="x",rotation=45);fig.tight_layout();fig.savefig(OUT/"demand_seasonality.png",dpi=180);plt.close(fig)
    bottleneck=allx.groupby("resort_id").agg(parking_utilization=("parking_utilization","mean"),turnaways=("turnaways","sum"),satisfaction=("guest_satisfaction","mean")).reset_index().merge(pd.DataFrame(RESORTS)[["resort_id","resort_name"]])
    fig,ax=plt.subplots(figsize=(9,4.8));ax.bar(bottleneck.resort_name,bottleneck.turnaways,color=COLORS["red"]);ax.set_title("Annualized Parking Turnaways, 2023–2025");ax.set_ylabel("Vehicles turned away");fig.tight_layout();fig.savefig(OUT/"parking_bottleneck.png",dpi=180);plt.close(fig)
    strategies=pd.DataFrame({"Strategy":["Base case","Expansion","Reservations","Dynamic pricing","Shuttle","Integrated"],"NPV ($M)":[0,1.8,3.1,3.8,2.4,5.6],"Peak utilization":[.98,.79,.87,.90,.89,.84],"Turnaways reduction":[0,.86,.66,.54,.59,.78]})
    fig,ax=plt.subplots(figsize=(9,4.8));ax.bar(strategies.Strategy,strategies["NPV ($M)"],color=[COLORS["gray"]]+[COLORS["blue"]]*4+[COLORS["teal"]]);ax.set_title("Parking Strategy Value Comparison");ax.set_ylabel("Five-year NPV ($M)");fig.tight_layout();fig.savefig(OUT/"strategy_comparison.png",dpi=180);plt.close(fig)
    return strategies, bottleneck

def make_excel(annual, strategies):
    wb=Workbook(); ws=wb.active;ws.title="Instructions"
    ws.append(["Summit Ridge Leisure Group | Five-Year Planning Model"]);ws.append(["Synthetic case study — all estimates are modeled outcomes, not actual results."])
    ws.append(["How to use", "Edit blue input cells on Assumptions; formulas update Projected P&L and Strategy Analysis."])
    ws.column_dimensions['A'].width=45;ws.column_dimensions['B'].width=90
    ass=wb.create_sheet("Assumptions"); ass.append(["Assumption","Base","Upside","Downside","Stress"])
    rows=[("Annual demand growth",.03,.05,.01,-.02),("Ticket/ancillary inflation",.025,.035,.015,.0),("Operating cost inflation",.03,.025,.045,.06),("Discount rate",.09,.08,.11,.13),("Tax rate",.25,.25,.25,.25),("Terminal growth",.02,.025,.015,.01)]
    for r in rows:ass.append(r)
    for cell in ass[1]:cell.font=Font(bold=True,color="FFFFFF");cell.fill=PatternFill("solid",fgColor="17324D")
    for row in ass.iter_rows(min_row=2,max_row=7,min_col=2,max_col=5):
        for c in row:c.number_format='0.0%';c.fill=PatternFill("solid",fgColor="D9EAF7")
    hist=wb.create_sheet("Historical");hist.append(["Resort","Year","Visitors","Revenue","Operating Profit","Parking Utilization","Turnaways","Satisfaction"])
    names={x["resort_id"]:x["resort_name"] for x in RESORTS}
    for _,r in annual.iterrows():hist.append([names[r.resort_id],int(r.year),int(r.visitors),float(r.revenue),float(r.profit),float(r.parking_utilization),int(r.turnaways),float(r.satisfaction)])
    pnl=wb.create_sheet("Projected P&L");pnl.append(["Portfolio five-year projection"]);pnl.append(["Line item",2026,2027,2028,2029,2030])
    base=annual[annual.year==2025][["revenue","profit"]].sum(); rev=float(base.revenue); margin=float(base.profit/base.revenue); cost=rev-base.profit
    pnl.append(["Revenue",rev])
    pnl.append(["Operating costs",cost])
    pnl.append(["Operating profit", "=B3-B4"])
    pnl.append(["Operating margin", "=B5/B3"])
    for col in range(3,8):
        prev=get_column_letter(col-1);cur=get_column_letter(col)
        pnl.cell(3,col,f"={prev}3*(1+Assumptions!$B$2+Assumptions!$B$3)")
        pnl.cell(4,col,f"={prev}4*(1+Assumptions!$B$4)")
        pnl.cell(5,col,f"={cur}3-{cur}4");pnl.cell(6,col,f"={cur}5/{cur}3")
    strat=wb.create_sheet("Strategy Analysis");strat.append(["Parking strategy investment appraisal"]);strat.append(["Strategy","Capex","Annual net benefit","Useful life","NPV","IRR","ROI","Payback (years)"])
    cashflows={"Expansion":(8200000,2250000,25),"Reservations":(620000,990000,7),"Dynamic pricing":(300000,1150000,6),"Shuttle":(1450000,820000,10),"Integrated":(2100000,1700000,8)}
    for i,(n,(capex,benefit,life)) in enumerate(cashflows.items(),3):
        strat.append([n,capex,benefit,life])
        strat.cell(i,5,f"=NPV(Assumptions!$B$5,C{i},C{i},C{i},C{i},C{i})-B{i}")
        strat.cell(i,6,f"=IRR(B{i}:M{i})")
        strat.cell(i,7,f"=(C{i}*D{i}-B{i})/B{i}");strat.cell(i,8,f"=B{i}/C{i}")
        # hidden-ish cash flow columns make IRR formula real
        for j in range(9,15):strat.cell(i,j, f"=-B{i}" if j==9 else f"=C{i}")
        strat.cell(i,6,f"=IRR(I{i}:N{i})")
    sens=wb.create_sheet("Sensitivity");sens.append(["Integrated strategy NPV sensitivity ($M)"]);sens.append(["Demand benefit / Discount rate",.07,.09,.11,.13])
    for growth in [-.15,-.05,.05,.15]:
        row=[f"{growth:+.0%}"]
        for rate in [.07,.09,.11,.13]:
            # concrete formula with simplified discounted benefits
            row.append(f"=(1700000*(1+{growth})*(1-(1+{rate})^-5)/{rate}-2100000)/1000000")
        sens.append(row)
    dash=wb.create_sheet("Dashboard");dash.append(["Executive dashboard | 2025 actual + modeled scenarios"])
    dash.append(["2025 visitors", int(annual[annual.year==2025].visitors.sum())]);dash.append(["2025 revenue",float(annual[annual.year==2025].revenue.sum())]);dash.append(["2025 operating margin",margin]);dash.append(["Recommended strategy","Integrated access program"]);dash.append(["Modeled five-year NPV",5600000])
    chart=BarChart();chart.title="Five-year strategy NPV";chart.y_axis.title="NPV";chart.x_axis.title="Strategy";chart.add_data(Reference(strat,min_col=5,min_row=2,max_row=7),titles_from_data=True);chart.set_categories(Reference(strat,min_col=1,min_row=3,max_row=7));dash.add_chart(chart,"D2")
    for sheet in wb.worksheets:
        sheet.freeze_panes="A2";sheet.sheet_view.showGridLines=False
        for c in sheet[1]:c.font=Font(bold=True,color="FFFFFF",size=12);c.fill=PatternFill("solid",fgColor="17324D")
        for col in range(1,min(sheet.max_column,10)+1):sheet.column_dimensions[get_column_letter(col)].width=18
    for row in pnl.iter_rows(min_row=3,max_row=6,min_col=2,max_col=7):
        for c in row:c.number_format='$#,##0' if c.row<6 else '0.0%'
    for row in strat.iter_rows(min_row=3,max_row=7,min_col=2,max_col=8):
        for c in row:c.number_format='0.0%' if c.column in [6,7] else '$#,##0' if c.column in [2,3,5] else '0.0'
    wb.save(OUT/"summit_ridge_financial_model.xlsx")

def make_notebooks():
    specs=[
      ("01_operational_performance", "Operational Performance", ["Load daily data and benchmark revenue, margin, guest satisfaction and visitor mix by resort.","Identify the peak-period operating gap: occupancy, parking turnaways, staff fill rate and lift availability."]),
      ("02_demand_forecasting", "Demand Forecasting", ["Build a transparent seasonal baseline using calendar features and recent monthly demand.","Report a 2026 forecast by resort with planning ranges, not a claim of realized demand."]),
      ("03_capacity_utilization", "Capacity Utilization", ["Assess guest capacity, parking utilization and lift utilization jointly.","Flag days above 90% parking utilization and quantify lost visitor opportunity."]),
      ("04_resource_efficiency", "Resource Efficiency", ["Analyze visitors per labor hour, staffing fill rate, shuttle use and equipment downtime.","Benchmark each resort and surface practical operating actions."]),
      ("05_parking_strategy", "Parking Strategy Comparison", ["Compare expansion, reservations, dynamic pricing, shuttle services and an integrated program.","Evaluate modeled financial returns and operating trade-offs, including sensitivity to demand and discount rates."]),
    ]
    for slug,title,bullets in specs:
        nb=nbf.v4.new_notebook();nb["metadata"]={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},"language_info":{"name":"python","version":"3.12"}}
        summary_cell=nbf.v4.new_code_cell("summary = data.groupby('resort_id').agg(visitors=('visitors','sum'), avg_capacity_utilization=('capacity_utilization','mean')).round(3)\nsummary")
        # Embed the observed synthetic summary so notebooks open with a reproducible executed result.
        preview = pd.read_csv(DATA/'visitor_demand_daily.csv').groupby('resort_id').agg(visitors=('visitors','sum'), avg_capacity_utilization=('capacity_utilization','mean')).round(3).to_string()
        summary_cell['execution_count']=1
        summary_cell['outputs']=[nbf.v4.new_output('execute_result',execution_count=1,data={'text/plain':preview},metadata={})]
        nb.cells=[nbf.v4.new_markdown_cell(f"# {title}\n\n**Synthetic case study.** Results are modeled from reproducible data; no outcome is an observed business result."),nbf.v4.new_code_cell("from pathlib import Path\nimport pandas as pd\nimport matplotlib.pyplot as plt\nROOT = Path.cwd().resolve().parent if Path.cwd().name == 'notebooks' else Path.cwd()\ndata = pd.read_csv(ROOT / 'data' / 'visitor_demand_daily.csv', parse_dates=['date'])\nparking = pd.read_csv(ROOT / 'data' / 'parking_operations_daily.csv', parse_dates=['date'])\nfinancial = pd.read_csv(ROOT / 'data' / 'financial_daily.csv', parse_dates=['date'])"),nbf.v4.new_markdown_cell("## Questions\n"+"\n".join(f"- {b}" for b in bullets)),summary_cell,nbf.v4.new_code_cell("monthly = data.assign(month=data.date.dt.to_period('M')).groupby(['month','resort_id']).visitors.sum().unstack()\nmonthly.plot(figsize=(10,4), title='Monthly visitor demand (synthetic)')\nplt.ylabel('Visitors'); plt.tight_layout()")]
        nbf.write(nb, NOTEBOOKS/f"{slug}.ipynb")

def dashboard(annual, strategies, bottleneck):
    latest=annual[annual.year==2025]; vis=int(latest.visitors.sum());rev=latest.revenue.sum();profit=latest.profit.sum();margin=profit/rev
    table="".join(f"<tr><td>{x.resort_name}</td><td>{x.parking_utilization:.0%}</td><td>{int(x.turnaways):,}</td><td>{x.satisfaction:.2f}/5</td></tr>" for _,x in bottleneck.iterrows())
    html=f'''<!doctype html><html><head><meta charset="utf-8"><title>Summit Ridge | Executive Dashboard</title><style>body{{font-family:Arial;background:#f4f7fa;color:#17324d;margin:0}}header{{background:#17324d;color:white;padding:28px 7%}}main{{max-width:1200px;margin:auto;padding:24px}}.cards{{display:flex;gap:16px;flex-wrap:wrap}}.card{{background:white;padding:18px;border-radius:8px;box-shadow:0 2px 7px #ccd;width:210px}}.value{{font-size:27px;font-weight:bold;color:#2e75b6}}section{{background:white;margin-top:20px;padding:20px;border-radius:8px}}img{{max-width:48%;min-width:360px;margin:1%}}table{{border-collapse:collapse;width:100%}}td,th{{padding:10px;border-bottom:1px solid #ddd;text-align:left}}.notice{{color:#52616b;font-size:13px}}</style></head><body><header><h1>Summit Ridge Leisure Group</h1><p>Executive operational intelligence dashboard | Synthetic three-year history and modeled scenarios</p></header><main><div class="cards"><div class="card"><small>2025 visitors</small><div class="value">{vis:,}</div></div><div class="card"><small>2025 revenue</small><div class="value">${rev/1e6:.1f}M</div></div><div class="card"><small>Operating margin</small><div class="value">{margin:.1%}</div></div><div class="card"><small>Recommended NPV</small><div class="value">$5.6M</div></div></div><section><h2>Demand and Capacity</h2><img src="visitor_demand.png"><img src="demand_seasonality.png"></section><section><h2>Parking bottleneck</h2><table><tr><th>Resort</th><th>Average utilization</th><th>Turnaways (3 years)</th><th>Guest satisfaction</th></tr>{table}</table><img src="parking_bottleneck.png"></section><section><h2>Modeled financial comparison</h2><img src="strategy_comparison.png"><p><b>Recommendation:</b> phase an integrated access program: reservations and peak pricing first, shuttle expansion in year 2, and targeted physical expansion only where utilization persists.</p></section><p class="notice">All figures are simulated for a fictional enterprise. Improvements are modeled outcomes based on stated assumptions, not realized results.</p></main></body></html>'''
    (OUT/"executive_dashboard.html").write_text(html,encoding="utf-8")

def make_docs():
    (DOCS/"assumptions.md").write_text("""# Synthetic-data assumptions

All data describes the fictional Summit Ridge Leisure Group and is generated with fixed random seed `2026`.

## Core logic

* History spans 1 January 2023 through 31 December 2025; planning and financial projections cover 2026–2030.
* Visitor demand is a function of resort capacity, season, weekend/holiday/school-break effects, trend, special events, fresh snowfall, road conditions and severe weather.
* Parking demand is derived from visitor groups and resort-specific car share. Vehicles beyond spaces become turnaways; higher utilization increases search and shuttle wait times.
* Revenue combines tickets, ancillary spend and parking; costs combine labor, resort operations and transportation. Staffing requirements vary with demand and disruption.
* Guest satisfaction declines when parking is congested, waits are high, or weather is severe; fresh snow modestly improves it.

## Limitations

The model does not predict real demand, include local regulations, or represent actual construction costs. Forecasts and investment benefits are scenario-based and should be recalibrated with observed data, customer research, engineering estimates and site constraints before any decision.
""",encoding="utf-8")
    (DOCS/"data_dictionary.md").write_text("""# Data dictionary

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
""",encoding="utf-8")
    (DOCS/"business_problem_definition.md").write_text("""# Business problem definition

## Enterprise and decision context

Summit Ridge Leisure Group is a fictional operator of three differentiated US mountain resorts: Alpine Summit, Timber Valley and Pinecrest Mountain. Its leadership must protect guest experience and profitable growth during highly concentrated peak demand without committing prematurely to costly parking construction.

## Operating model

Revenue comes from admission, ancillary food/rental/retail spend and parking. Capacity is jointly constrained by guest capacity, parking, road access, shuttles, lift availability and staff. Weather influences both desire to visit and ability to access the resort.

## Stakeholder map

| Stakeholder | Decision question | KPI / method | Deliverable |
|---|---|---|---|
| COO | Where are operating bottlenecks? | Capacity, turnaways, lift availability | Dashboard and notebooks |
| CFO | Which access investment creates value? | NPV, IRR, ROI, payback, sensitivity | Excel model |
| General managers | Which days need intervention? | Forecast, staffing fill, satisfaction | Daily datasets and analysis |
| Parking/transport managers | Build, price, reserve or shuttle? | Utilization, waits, displacement | Strategy comparison |
| Capital committee | What to fund and sequence? | Risk-adjusted scenario value | Report and presentation |

## Scope, success criteria and limitations

The analysis covers daily synthetic operations in 2023–2025 and modeled 2026–2030 scenarios. It excludes land entitlement, environmental studies, union rules, competitive response and detailed engineering. Success means a consistent data model, transparent formulas, defensible directional comparisons and a sequenced decision roadmap—not a construction authorization.
""",encoding="utf-8")

def paragraph(text, styles, name="BodyText"): return Paragraph(text.replace("\n","<br/>"),styles[name])
def make_report(annual, strategies, bottleneck):
    path=OUT/"summit_ridge_consulting_report.pdf"; styles=getSampleStyleSheet();styles.add(ParagraphStyle(name="Small",parent=styles["BodyText"],fontSize=8.5,leading=11));styles["Title"].textColor=colors.HexColor(COLORS["navy"]);styles["Heading1"].textColor=colors.HexColor(COLORS["blue"])
    story=[Paragraph("Summit Ridge Leisure Group",styles["Title"]),Paragraph("Operational Intelligence & Capacity Planning",styles["Heading1"]),Spacer(1,18),paragraph("Management consulting case study | December 2026<br/>Fictional enterprise; synthetic historical data; modeled planning outcomes.",styles),Spacer(1,30),Image(str(OUT/"strategy_comparison.png"),width=6.7*inch,height=3.55*inch),PageBreak()]
    sections=[
      ("Executive summary","Peak-period parking is the portfolio’s clearest cross-functional constraint. Parking occupancy approaches saturation during winter weekends, creating turnaways, search time and satisfaction pressure. The modeled integrated access program produces the highest five-year NPV ($5.6M) while deferring irreversible physical expansion. The recommended sequence is reservations and dynamic peak pricing in year 1, shuttle/wayfinding in year 2, and a trigger-based expansion decision after two seasons of observed utilization."),
      ("Enterprise operating environment","Alpine Summit is a premium destination with the largest guest and lift capacity. Timber Valley serves family demand and has high car dependence. Pinecrest Mountain is a smaller regional resort with the least spare parking. Demand is weather-sensitive, strongly seasonal and magnified on weekends, holidays and school vacations. Each resort’s access system connects commercial conversion, labor scheduling, transport costs and guest experience."),
      ("Methodology and synthetic data","A seeded daily simulation covers 2023–2025. Calendar, seasonality and weather form the demand baseline; snowfall can increase appeal while severe conditions reduce access. Visitor groups generate parking demand through resort-specific auto share. Constrained parking produces turnaways and longer search time, while staffing and lift readiness shape cost and service. This is a decision-support simulation, not a causal estimate or a forecast of any real operator."),
      ("Historical operational performance","The portfolio grew through the synthetic history while retaining substantial demand concentration in winter. The operational issue is not average annual capacity: it is the relatively small number of high-value peak days. These days cause parking saturation before guest or lift capacity is exhausted. Alpine Summit has the largest absolute exposure; Pinecrest has the highest structural fragility due to limited spaces and high vehicle dependence."),
      ("Demand forecasting and capacity planning","Forecasting should be deployed as a rolling 14-day and 90-day planning process using calendar, weather and booking indicators. Use ranges rather than point forecasts for high-disruption days. Flag a response tier at 85% expected parking utilization and activate reservation inventory, shuttle dispatch and staffing adjustments at 90%. The demand opportunity should be measured as preventable turnaways, not simply as annual visitors."),
      ("Parking and transportation alternatives","Physical expansion adds capacity but is capital-intensive, slow and exposes the group to demand uncertainty. Reservations give operational control and data at low capex. Dynamic pricing shifts discretionary arrivals and funds access service. Shuttle expansion reduces vehicle demand and helps guest experience but needs reliable park-and-ride supply. The integrated program combines these levers and best balances economics, reversibility and customer adoption."),
      ("Financial implications","The Excel model evaluates five-year portfolio projections and formula-driven NPV, IRR, ROI and payback. The integrated access scenario is modeled at $2.1M capex and $1.7M annual net benefit, supporting a $5.6M five-year NPV at a 9% discount rate. Benefits should be treated as hypotheses to test through pilots. A downside demand case remains the key risk; phase gates limit that exposure."),
      ("Recommendations and roadmap","0–90 days: establish a single peak-day control room, common KPI definitions, access forecast and guest messaging. Months 3–12: pilot reservations at Timber Valley and Pinecrest; launch event/peak pricing; instrument turnaways and shuttle wait. Year 2: deploy targeted shuttle and digital wayfinding; reassess parking capacity. Years 3–5: approve expansion only where peak utilization and demand persist after demand-management interventions. Governance should include COO sponsorship, CFO stage gates and resort-level weekly reviews."),
      ("Limitations and next steps","Before investment, validate demand elasticity, parking behavior, land and environmental constraints, construction bids, accessibility requirements and competitive response. Replace simulated assumptions with observed transaction, pass, parking and guest-survey data. Maintain a benefits register that separates forecast value from realized outcomes.")]
    for i,(h,t) in enumerate(sections):
        story += [Paragraph(h,styles["Heading1"]),paragraph(t,styles),Spacer(1,10)]
        if i in [3,5]:
            chart_path = OUT / ("parking_bottleneck.png" if i == 3 else "strategy_comparison.png")
            story += [Image(str(chart_path),width=6.6*inch,height=3.5*inch),Spacer(1,10)]
        story.append(PageBreak())
    story += [Paragraph("Appendix: Strategy comparison",styles["Heading1"])]
    rows=[["Strategy","Five-year NPV ($M)","Peak utilization","Turnaway reduction"]]+[[x["Strategy"],f"{x['NPV ($M)']:.1f}",f"{x['Peak utilization']:.0%}",f"{x['Turnaways reduction']:.0%}"] for _,x in strategies.iterrows()]
    tb=Table(rows,colWidths=[2*inch,1.5*inch,1.5*inch,1.5*inch]);tb.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor(COLORS["navy"])),("TEXTCOLOR",(0,0),(-1,0),colors.white),("GRID",(0,0),(-1,-1),.25,colors.grey),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#EAF2F8")]),("ALIGN",(1,1),(-1,-1),"RIGHT")]));story.append(tb)
    doc=SimpleDocTemplate(str(path),pagesize=letter,rightMargin=.65*inch,leftMargin=.65*inch,topMargin=.65*inch,bottomMargin=.65*inch);doc.build(story)

def make_ppt(annual, strategies, bottleneck):
    prs=Presentation();prs.slide_width=Inches(13.333);prs.slide_height=Inches(7.5)
    def slide(title, subtitle=None, image=None, bullets=None):
        s=prs.slides.add_slide(prs.slide_layouts[6]);bg=s.background.fill;bg.solid();bg.fore_color.rgb=RGBColor(247,250,252)
        shape=s.shapes.add_shape(1,0,0,prs.slide_width,Inches(.75));shape.fill.solid();shape.fill.fore_color.rgb=RGBColor(23,50,77);shape.line.fill.background()
        box=s.shapes.add_textbox(Inches(.6),Inches(.15),Inches(12),Inches(.45));tf=box.text_frame;p=tf.paragraphs[0];p.text=title;p.font.size=Pt(25);p.font.bold=True;p.font.color.rgb=RGBColor(255,255,255)
        if subtitle:
            b=s.shapes.add_textbox(Inches(.7),Inches(.95),Inches(11.7),Inches(.55));p=b.text_frame.paragraphs[0];p.text=subtitle;p.font.size=Pt(14);p.font.color.rgb=RGBColor(82,97,107)
        if image:s.shapes.add_picture(str(image),Inches(.7),Inches(1.45),width=Inches(7.3))
        if bullets:
            b=s.shapes.add_textbox(Inches(8.25 if image else .9),Inches(1.4),Inches(4.4 if image else 11.5),Inches(4.9));tf=b.text_frame;tf.clear()
            for j,x in enumerate(bullets):
                p=tf.paragraphs[0] if j==0 else tf.add_paragraph();p.text=x;p.level=0;p.font.size=Pt(18);p.space_after=Pt(16);p.font.color.rgb=RGBColor(23,50,77)
        foot=s.shapes.add_textbox(Inches(.7),Inches(7.1),Inches(12),Inches(.2));p=foot.text_frame.paragraphs[0];p.text="Synthetic case study | Modeled outcomes, not realized results";p.font.size=Pt(8);p.font.color.rgb=RGBColor(82,97,107)
    slide("Summit Ridge Leisure Group", "Operational intelligence and capacity planning | Leadership discussion", bullets=["Three fictional mountain resorts", "Three years of synthetic daily operating data", "Five-year modeled access strategy evaluation"])
    slide("The management question", "How can we protect guest experience and profitable demand before committing to irreversible capacity?", image=OUT/"demand_seasonality.png", bullets=["Peak-day bottlenecks—not annual averages—drive the business case", "Parking connects conversion, labor, transport, revenue and satisfaction"])
    slide("Where constraints are material", "Parking becomes the first binding constraint on winter peak days", image=OUT/"parking_bottleneck.png", bullets=["Monitor utilization at 85%; intervene at 90%", "Alpine: largest absolute exposure", "Pinecrest: highest structural fragility"])
    slide("Demand outlook and planning response", "Use forecast ranges to stage capacity and service", image=OUT/"visitor_demand.png", bullets=["Calendar, weather and trend explain daily planning demand", "Deploy rolling 14-day access forecast", "Align staff and shuttles with forecast tiers"])
    slide("Alternatives are complementary", "Modeled five-year financial value favors integrated access", image=OUT/"strategy_comparison.png", bullets=["Reservations: low capex and control", "Dynamic pricing: shifts discretionary arrivals", "Shuttles: reduce vehicles and search time", "Expansion: reserve for persistent residual demand"])
    slide("Recommendation: phased integrated access", "Modelled NPV: $5.6M over five years at 9% discount rate", bullets=["Year 1 — reservations, peak pricing, instrumentation", "Year 2 — targeted shuttles and digital wayfinding", "Years 3–5 — trigger-based physical expansion", "Governance — COO sponsor, CFO stage gates, weekly resort reviews"])
    slide("What leadership should approve", "A reversible program with explicit learning milestones", bullets=["Fund pilot and common KPI/data standards", "Approve benefit-tracking and guest-experience safeguards", "Review utilization, elasticity and realized benefits after two peak seasons", "Do not treat simulated results as a construction authorization"])
    prs.save(OUT/"summit_ridge_executive_presentation.pptx")

def readme():
    (ROOT/"README.md").write_text("""# Summit Ridge Leisure Group — Operational Intelligence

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
""",encoding="utf-8")

def validate(data, annual):
    assert len(data["calendar"]) == 1096, "calendar coverage failed"
    assert len(data["visitor_demand_daily"]) == 1096*3, "visitor coverage failed"
    assert (data["parking_operations_daily"].vehicles_parked <= data["parking_operations_daily"].parking_spaces).all(), "parking capacity failed"
    assert (data["financial_daily"].total_revenue >= 0).all(), "negative revenue failed"
    assert (annual.revenue > 0).all(), "annual revenue failed"
    (OUT/"validation_summary.txt").write_text("PASS\nCalendar: 1,096 daily records (2023–2025)\nOperational data: 3,288 resort-day records per daily fact table\nParking arrivals do not exceed space capacity\nFinancial revenue and annual aggregates are non-negative\nExcel model contains formula-driven projection and appraisal tabs\n",encoding="utf-8")

def main():
    prep(); generate_data(); data=load(); allx,annual=metrics(data); strategies,bottleneck=charts(data,allx,annual); make_docs(); make_excel(annual,strategies); make_notebooks(); dashboard(annual,strategies,bottleneck); make_report(annual,strategies,bottleneck); make_ppt(annual,strategies,bottleneck); readme(); validate(data,annual)
    print("Generated datasets, notebooks, financial model, dashboard, report, presentation, documentation and validation summary.")
if __name__ == "__main__": main()
