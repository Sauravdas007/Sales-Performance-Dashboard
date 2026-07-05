from pathlib import Path
import subprocess
import sys
import time

BASE_DIR = Path(__file__).resolve().parent.parent

steps = [

("Generate Sample Data",
 BASE_DIR/"data"/"generate_data.py"),

("Clean Data",
 BASE_DIR/"python"/"clean_data.py"),

("Load SQLite Database",
 BASE_DIR/"sql"/"load_data.py"),

("Generate Excel Reports",
 BASE_DIR/"sql"/"export_reports.py"),

("Format Reports",
 BASE_DIR/"python"/"automate_excel.py"),

("Create Dashboard",
 BASE_DIR/"python"/"create_dashboard.py")

]

print("\n")
print("="*70)
print(" SALES PERFORMANCE DASHBOARD AUTOMATION PIPELINE ")
print("="*70)

start=time.time()

for title,script in steps:

    print(f"\n>> {title}")

    subprocess.run(
        [sys.executable,str(script)],
        check=True
    )

end=time.time()

print("\n")
print("="*70)
print("PIPELINE COMPLETED SUCCESSFULLY")
print("="*70)

print(f"\nExecution Time : {round(end-start,2)} seconds")