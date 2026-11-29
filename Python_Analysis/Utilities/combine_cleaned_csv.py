
from pathlib import Path
import csv
from openpyxl import Workbook

# Folder containing cleaned CSV files
csv_folder = Path(
    r"C:\Users\user\OneDrive\Documents\Data Analyst\Projects\Supply_Chain_Analytics\SQL_Analysis\CSV_Import"
)

# Output Excel workbook
output_file = Path("All_Cleaned_Datasets.xlsx")

csv_files = sorted(csv_folder.glob("*.csv"))

if not csv_files:
    print("No CSV files found. Check the folder path.")
    raise SystemExit

workbook = Workbook()
workbook.remove(workbook.active)

used_names = set()

for csv_file in csv_files:
    # Create a valid, unique Excel sheet name
    sheet_name = csv_file.stem[:31]
    original_name = sheet_name
    counter = 1

    while sheet_name in used_names:
        suffix = f"_{counter}"
        sheet_name = original_name[:31-len(suffix)] + suffix
        counter += 1

    used_names.add(sheet_name)
    sheet = workbook.create_sheet(title=sheet_name)

    with csv_file.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file)

        for row in reader:
            sheet.append(row)

    print(f"Added: {csv_file.name}")

workbook.save(output_file)

print(f"\nSuccessfully combined {len(csv_files)} CSV files.")
print(f"Saved workbook: {output_file.resolve()}")
