
import pandas as pd
from pathlib import Path

# Original dataset location
file_path = Path(
    r"C:\Users\user\OneDrive\Documents\Data Analyst\Projects\Supply_Chain_Analytics\Dataset\raw\Supply_Chain_Procurement.xlsx"
)

# Load all sheets
sheets = pd.read_excel(file_path, sheet_name=None)

print("TOTAL SHEETS:", len(sheets))

# Inspect each sheet
for sheet_name, df in sheets.items():

    print("\n" + "=" * 60)
    print("SHEET:", sheet_name)
    print("=" * 60)

    print("Rows and Columns:", df.shape)

    print("\nColumn Names:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:", df.duplicated().sum())

    print("\nFirst 5 Records:")
    print(df.head())
