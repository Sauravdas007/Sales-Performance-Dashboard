from pathlib import Path
import shutil

import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import LineChart, BarChart, PieChart, Reference

BASE_DIR = Path(__file__).resolve().parent.parent

REPORT_DIR = BASE_DIR / "reports"
DASHBOARD_DIR = BASE_DIR / "dashboard"

DASHBOARD_DIR.mkdir(exist_ok=True)

SOURCE = REPORT_DIR / "Sales Analytics Report.xlsx"
OUTPUT = DASHBOARD_DIR / "Sales Dashboard.xlsx"

if not SOURCE.exists():
    raise FileNotFoundError(
        "\nSales Analytics Report.xlsx not found.\n"
        "Run export_reports.py first.\n"
    )

shutil.copy(SOURCE, OUTPUT)

wb = load_workbook(OUTPUT)

# ---------------------------------------------------
# Create Executive Dashboard
# ---------------------------------------------------

if "Executive Dashboard" in wb.sheetnames:
    del wb["Executive Dashboard"]

dashboard = wb.create_sheet("Executive Dashboard", 0)

dashboard.sheet_view.showGridLines = False

# Theme

NAVY = "1F4E78"
LIGHT = "F4F6F8"

header_fill = PatternFill("solid", fgColor=NAVY)
card_fill = PatternFill("solid", fgColor="FFFFFF")

title_font = Font(size=18, bold=True, color="FFFFFF")
label_font = Font(size=10, bold=True)
value_font = Font(size=16, bold=True)

thin = Side(style="thin", color="CCCCCC")

border = Border(
    left=thin,
    right=thin,
    top=thin,
    bottom=thin
)

center = Alignment(horizontal="center", vertical="center")

for r in range(1,45):
    for c in range(1,18):
        dashboard.cell(r,c).fill = PatternFill("solid",fgColor=LIGHT)

dashboard.merge_cells("A1:Q2")

cell = dashboard["A1"]

cell.value = "SALES PERFORMANCE DASHBOARD"

cell.fill = header_fill

cell.font = title_font

cell.alignment = center

# ---------------------------------------------------
# KPI Cards
# ---------------------------------------------------

cards = [

("Revenue","B4:C6"),

("Orders","E4:F6"),

("Customers","H4:I6"),

("AOV","K4:L6"),

("Profit","N4:O6")

]

for title, rng in cards:

    dashboard.merge_cells(rng)

    c = dashboard[rng.split(":")[0]]

    c.value = title

    c.font = value_font

    c.alignment = center

    c.fill = card_fill

for row in dashboard.iter_rows(min_row=4,max_row=6,min_col=2,max_col=15):

    for cell in row:

        cell.border = border

# ---------------------------------------------------
# Read report sheets
# ---------------------------------------------------

monthly = wb["Monthly Sales"]

regional = wb["Regional Performance"]

product = wb["Product Performance"]

# ---------------------------------------------------
# Monthly Sales Chart
# ---------------------------------------------------

line = LineChart()

data = Reference(
    monthly,
    min_col=2,
    min_row=1,
    max_row=monthly.max_row
)

cats = Reference(
    monthly,
    min_col=1,
    min_row=2,
    max_row=monthly.max_row
)

line.add_data(data,titles_from_data=True)

line.set_categories(cats)

line.title = "Monthly Revenue"

line.height = 7

line.width = 12

dashboard.add_chart(line,"A10")

# ---------------------------------------------------
# Regional Chart
# ---------------------------------------------------

bar = BarChart()

data = Reference(
    regional,
    min_col=2,
    min_row=1,
    max_row=regional.max_row
)

cats = Reference(
    regional,
    min_col=1,
    min_row=2,
    max_row=regional.max_row
)

bar.add_data(data,titles_from_data=True)

bar.set_categories(cats)

bar.title = "Regional Revenue"

bar.height = 7

bar.width = 10

dashboard.add_chart(bar,"J10")

# ---------------------------------------------------
# Category Pie
# ---------------------------------------------------

if "Category Performance" in wb.sheetnames:

    cat = wb["Category Performance"]

    pie = PieChart()

    data = Reference(cat,min_col=2,min_row=1,max_row=cat.max_row)

    labels = Reference(cat,min_col=1,min_row=2,max_row=cat.max_row)

    pie.add_data(data,titles_from_data=True)

    pie.set_categories(labels)

    pie.title="Category Revenue"

    dashboard.add_chart(pie,"A26")

wb.save(OUTPUT)

print("\nDashboard Created Successfully.")