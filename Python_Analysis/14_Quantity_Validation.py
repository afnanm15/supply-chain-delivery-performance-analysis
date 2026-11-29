
import pandas as pd

file_path = r"C:\Users\user\OneDrive\Documents\Data Analyst\Projects\Supply_Chain_Analytics\Dataset\raw\Supply_Chain_Procurement.xlsx"

df = pd.read_excel(
    file_path,
    sheet_name="Quantity_Log"
)

print("=" * 60)
print("QUANTITY VALIDATION INVESTIGATION")
print("=" * 60)

# Check the structure
print("\nDATA TYPES")
print(df.dtypes)

print("\nTOTAL RECORDS:", len(df))

# Check missing values
print("\nMISSING VALUES")
print(df.isna().sum())

# Check quantity types
print("\nQUANTITY TYPE COUNTS")
print(df["Quantity_Type"].value_counts(dropna=False))

# Check duplicate records
print("\nEXACT DUPLICATE ROWS:", df.duplicated().sum())

# Check repeated PO line and quantity type combinations
print(
    "\nDUPLICATE PO LINE + QUANTITY TYPE COMBINATIONS:",
    df.duplicated(
        subset=["PO_Line_ID", "Quantity_Type"]
    ).sum()
)

# Check quantity statistics
print("\nQUANTITY STATISTICS")
print(df["Quantity"].describe())

# Check zero and negative quantities
print("\nZERO QUANTITIES:", (df["Quantity"] == 0).sum())
print("NEGATIVE QUANTITIES:", (df["Quantity"] < 0).sum())

print("\nInvestigation completed.")

