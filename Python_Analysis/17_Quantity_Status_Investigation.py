
import pandas as pd

file_path = r"C:\Users\user\OneDrive\Documents\Data Analyst\Projects\Supply_Chain_Analytics\Dataset\raw\Supply_Chain_Procurement.xlsx"

# Load procurement data
h1 = pd.read_excel(file_path, sheet_name="Procurement_H1")
h2 = pd.read_excel(file_path, sheet_name="Procurement_H2")

procurement = pd.concat([h1, h2], ignore_index=True)

# Load quantity data
quantity = pd.read_excel(file_path, sheet_name="Quantity_Log")

quantity["Quantity_Type"] = (
    quantity["Quantity_Type"].str.strip().str.title()
)

pivot = quantity.pivot(
    index="PO_Line_ID",
    columns="Quantity_Type",
    values="Quantity"
).reset_index()

pivot["Difference"] = (
    pivot["Ordered"] - pivot["Received"] - pivot["Rejected"]
)

# Join procurement status
result = pivot.merge(
    procurement[
        ["PO_Line_ID", "PO_Status", "Supplier_ID"]
    ],
    on="PO_Line_ID",
    how="left"
)

print("=" * 65)
print("QUANTITY AND PROCUREMENT STATUS INVESTIGATION")
print("=" * 65)

print("\nPROCUREMENT STATUS COUNTS")
print(result["PO_Status"].value_counts(dropna=False))

print("\nRECONCILIATION BY PROCUREMENT STATUS")
print(
    result.groupby("PO_Status")["Difference"]
    .agg(["count", "mean", "min", "max"])
)

print("\nZERO RECEIVED AND REJECTED BY STATUS")
print(
    result[
        (result["Received"] == 0) &
        (result["Rejected"] == 0)
    ]["PO_Status"].value_counts(dropna=False)
)

print("\nFULLY RECEIVED BUT ALSO REJECTED")
print(
    result[
        (result["Received"] == result["Ordered"]) &
        (result["Rejected"] > 0)
    ][["PO_Status"]].value_counts(dropna=False)
)

print("\nInvestigation completed.")

