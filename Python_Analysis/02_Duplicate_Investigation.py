
import pandas as pd
from pathlib import Path

# Dataset location
file_path = Path(
    r"C:\Users\user\OneDrive\Documents\Data Analyst\Projects\Supply_Chain_Analytics\Dataset\raw\Supply_Chain_Procurement.xlsx"
)

# Load procurement sheets
h1 = pd.read_excel(file_path, sheet_name="Procurement_H1")
h2 = pd.read_excel(file_path, sheet_name="Procurement_H2")

# Check duplicates in H1
print("\n========== PROCUREMENT H1 ==========")

duplicates_h1 = h1[h1.duplicated(keep=False)]

print("Duplicate records:", len(duplicates_h1))
print(duplicates_h1.to_string(index=False))

# Check duplicates in H2
print("\n========== PROCUREMENT H2 ==========")

duplicates_h2 = h2[h2.duplicated(keep=False)]

print("Duplicate records:", len(duplicates_h2))
print(duplicates_h2.to_string(index=False))

# Check duplicate PO Line IDs
print("\n========== DUPLICATE PO LINE IDS ==========")

print("H1 duplicate IDs:", h1["PO_Line_ID"].duplicated().sum())
print("H2 duplicate IDs:", h2["PO_Line_ID"].duplicated().sum())

# Check IDs appearing in both sheets
print("\n========== CROSS-SHEET ID CHECK ==========")

common_ids = set(h1["PO_Line_ID"]) & set(h2["PO_Line_ID"])

print("IDs appearing in both sheets:", len(common_ids))
print(sorted(common_ids))

print("\nDuplicate investigation completed.")
