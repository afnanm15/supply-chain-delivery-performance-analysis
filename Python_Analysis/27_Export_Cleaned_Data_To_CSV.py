
import pandas as pd
from pathlib import Path

project_path = Path(
    r"C:\Users\user\OneDrive\Documents\Data Analyst\Projects\Supply_Chain_Analytics"
)

input_file = (
    project_path / "Dataset" / "cleaned"
    / "Supply_Chain_Procurement_Cleaned_v4.xlsx"
)

output_folder = project_path / "SQL_Analysis" / "CSV_Import"
output_folder.mkdir(parents=True, exist_ok=True)

# Combine the two procurement sheets
h1 = pd.read_excel(input_file, sheet_name="Procurement_H1")
h2 = pd.read_excel(input_file, sheet_name="Procurement_H2")

procurement = pd.concat([h1, h2], ignore_index=True)

procurement.to_csv(
    output_folder / "Procurement.csv",
    index=False,
    encoding="utf-8-sig"
)

# Export the remaining nine tables
sheets = [
    "Supplier_Master",
    "Supplier_Risk_Rating",
    "Product_Master",
    "Warehouse_Master",
    "Buyer_Master",
    "Carrier_Master",
    "Quantity_Log",
    "Logistics_Shipments",
    "Procurement_Targets"
]

for sheet in sheets:
    df = pd.read_excel(input_file, sheet_name=sheet)

    df.to_csv(
        output_folder / f"{sheet}.csv",
        index=False,
        encoding="utf-8-sig"
    )

    print(f"{sheet}: {len(df)} records exported")

print("\nProcurement:", len(procurement), "records")
print("Total CSV files: 10")
print("Output:", output_folder)
