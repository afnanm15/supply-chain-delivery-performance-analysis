
import pandas as pd
from pathlib import Path

# Original dataset
file_path = Path(
    r"C:\Users\user\OneDrive\Documents\Data Analyst\Projects\Supply_Chain_Analytics\Dataset\raw\Supply_Chain_Procurement.xlsx"
)

# Output folder
output_folder = file_path.parent.parent / "cleaned"
output_folder.mkdir(parents=True, exist_ok=True)

# Load all sheets
sheets = pd.read_excel(file_path, sheet_name=None)

# Store cleaning results
cleaning_results = []

# Clean only the procurement sheets
for sheet_name in ["Procurement_H1", "Procurement_H2"]:

    df = sheets[sheet_name]

    before = len(df)

    # Remove exact duplicate rows
    df = df.drop_duplicates()

    after = len(df)

    removed = before - after

    # Update the sheet
    sheets[sheet_name] = df

    cleaning_results.append({
        "Sheet": sheet_name,
        "Original_Rows": before,
        "Duplicates_Removed": removed,
        "Remaining_Rows": after
    })

# Save a separate cleaned workbook
output_file = output_folder / "Supply_Chain_Procurement_Cleaned.xlsx"

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:

    for sheet_name, df in sheets.items():
        df.to_excel(writer, sheet_name=sheet_name, index=False)

# Display results
print("\n========== DUPLICATE CLEANING REPORT ==========")

for result in cleaning_results:
    print(result)

print("\nCleaned workbook saved at:")
print(output_file)

