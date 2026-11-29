
import pandas as pd

file_path = r"C:\Users\user\OneDrive\Documents\Data Analyst\Projects\Supply_Chain_Analytics\Dataset\raw\Supply_Chain_Procurement.xlsx"

df = pd.read_excel(
    file_path,
    sheet_name="Quantity_Log"
)

print("=" * 65)
print("QUANTITY RECONCILIATION INVESTIGATION")
print("=" * 65)

# Standardize category names temporarily for investigation
df["Quantity_Type"] = (
    df["Quantity_Type"].str.strip().str.title()
)

# Check zero quantities by category
print("\nZERO QUANTITIES BY CATEGORY")

zero_counts = df[df["Quantity"] == 0].groupby(
    "Quantity_Type"
).size()

print(zero_counts)

# Convert the quantity data into one row per PO line
pivot = df.pivot(
    index="PO_Line_ID",
    columns="Quantity_Type",
    values="Quantity"
)

print("\nQUANTITY RECORD COMPLETENESS")
print("Total PO lines:", len(pivot))
print("Missing Ordered:", pivot["Ordered"].isna().sum())
print("Missing Received:", pivot["Received"].isna().sum())
print("Missing Rejected:", pivot["Rejected"].isna().sum())

# Check quantity reconciliation
pivot["Expected_Total"] = (
    pivot["Received"] + pivot["Rejected"]
)

pivot["Difference"] = (
    pivot["Ordered"] - pivot["Expected_Total"]
)

mismatches = pivot[pivot["Difference"] != 0]

print("\nQUANTITY RECONCILIATION")
print("Matching PO lines:", len(pivot) - len(mismatches))
print("Mismatched PO lines:", len(mismatches))

if len(mismatches) > 0:
    print("\nMISMATCH EXAMPLES")
    print(
        mismatches[
            [
                "Ordered",
                "Received",
                "Rejected",
                "Expected_Total",
                "Difference"
            ]
        ].head(15).to_string()
    )

# Check zero quantity PO lines
zero_lines = pivot[
    (pivot["Ordered"] == 0)
    | (pivot["Received"] == 0)
    | (pivot["Rejected"] == 0)
]

print("\nPO LINES WITH AT LEAST ONE ZERO QUANTITY:")
print(len(zero_lines))

print("\nInvestigation completed.")

