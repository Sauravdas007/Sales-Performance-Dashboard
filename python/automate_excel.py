from pathlib import Path
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment

REPORT_DIR = Path(__file__).resolve().parent.parent / "reports"

header_fill = PatternFill(
    fill_type="solid",
    fgColor="1F4E78"
)

header_font = Font(
    bold=True,
    color="FFFFFF"
)

thin = Side(style="thin")

for file in REPORT_DIR.glob("*.xlsx"):

    wb = load_workbook(file)

    ws = wb.active

    for cell in ws[1]:

        cell.fill = header_fill

        cell.font = header_font

        cell.alignment = Alignment(horizontal="center")

        cell.border = Border(
            left=thin,
            right=thin,
            top=thin,
            bottom=thin
        )

    for column in ws.columns:

        length = max(len(str(cell.value)) if cell.value else 0 for cell in column)

        ws.column_dimensions[column[0].column_letter].width = length + 5

    ws.freeze_panes = "A2"

    wb.save(file)

print("Formatting Completed.")