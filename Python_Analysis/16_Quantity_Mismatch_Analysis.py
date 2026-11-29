
import pandas as pd

file_path = r"C:\Users\user\OneDrive\Documents\Data Analyst\Projects\Supply_Chain_Analytics\Dataset\raw\Supply_Chain_Procurement.xlsx"

df = pd.read_excel(file_path, sheet_name="Quantity_Log")

df["Quantity_Type"] = df["Quantity_Type"].str.strip().str.title()

pivot = df.pivot(
    index="PO_Line_ID",
    columns="Quantity_Type",
    values="Quantity"
)

pivot["Difference"] = (
    pivot["Ordered"] - pivot["Received"] - pivot["Rejected"]
)

print("=" * 60)
print("QUANTITY MISMATCH ANALYSIS")
print("=" * 60)

print("\nDIFFERENCE DISTRIBUTION")
print(pivot["Difference"].value_counts().sort_index())

print("\nMISMATCH SUMMARY")
print("Positive differences:", (pivot["Difference"] > 0).sum())
print("Negative differences:", (pivot["Difference"] < 0).sum())
print("Zero differences:", (pivot["Difference"] == 0).sum())

print("\nLARGEST POSITIVE DIFFERENCES")
print(
    pivot.sort_values("Difference", ascending=False)
    [["Ordered", "Received", "Rejected", "Difference"]]
    .head(10).to_string()
)

print("\nLARGEST NEGATIVE DIFFERENCES")
print(
    pivot.sort_values("Difference")
    [["Ordered", "Received", "Rejected", "Difference"]]
    .head(10).to_string()
)

print("\nInvestigation completed.")
