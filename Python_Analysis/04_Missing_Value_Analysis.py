
import pandas as pd

# Original dataset location
file_path = r"C:\Users\user\OneDrive\Documents\Data Analyst\Projects\Supply_Chain_Analytics\Dataset\raw\Supply_Chain_Procurement.xlsx"

# Load all sheets
workbook = pd.ExcelFile(file_path)

print("=" * 60)
print("MISSING VALUE INVESTIGATION")
print("=" * 60)

for sheet in workbook.sheet_names:

    # Skip README because it contains project documentation
    if sheet == "README":
        continue

    df = pd.read_excel(file_path, sheet_name=sheet)

    # Treat empty or whitespace-only cells as missing
    df = df.replace(r"^\s*$", pd.NA, regex=True)

    missing = df.isna().sum()
    missing_columns = missing[missing > 0]

    print(f"\nSHEET: {sheet}")
    print("-" * 50)

    if missing_columns.empty:
        print("No missing values found.")
    else:
        print("Columns containing missing values:")

        for column, count in missing_columns.items():
            print(f"{column}: {count} missing values")

            missing_rows = df[df[column].isna()].index + 2
            print("Excel row numbers:", list(missing_rows))

print("\nInvestigation completed.")

