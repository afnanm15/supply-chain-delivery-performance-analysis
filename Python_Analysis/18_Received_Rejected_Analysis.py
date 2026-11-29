
import pandas as pd

file_path = r"C:\Users\user\OneDrive\Documents\Data Analyst\Projects\Supply_Chain_Analytics\Dataset\raw\Supply_Chain_Procurement.xlsx"

quantity = pd.read_excel(
    file_path,
    sheet_name="Quantity_Log"
)

h1 = pd.read_excel(file_path, sheet_name="Procurement_H1")
h2 = pd.read_excel(file_path, sheet_name="Procurement_H2")

procurement = pd.concat([h1, h2], ignore_index=True)

quantity["Quantity_Type"] = (
    quantity["Quantity_Type"].str.strip().str.title()
)

pivot = quantity.pivot(
    index="PO_Line_ID",
    columns="Quantity_Type",
    values="Quantity"
).reset_index()

result = pivot.merge(
    procurement[["PO_Line_ID", "PO_Status"]],
    on="PO_Line_ID",
    how="left"
)

# Compare received quantity with ordered quantity
result["Received_vs_Ordered"] = "Equal"

result.loc[
    result["Received"] < result["Ordered"],
    "Received_vs_Ordered"
] = "Less"

result.loc[
    result["Received"] > result["Ordered"],
    "Received_vs_Ordered"
] = "Greater"

print("=" * 65)
print("RECEIVED AND REJECTED QUANTITY ANALYSIS")
print("=" * 65)

print("\nRECEIVED VS ORDERED")
print(result["Received_vs_Ordered"].value_counts())

print("\nRECEIVED VS ORDERED BY PROCUREMENT STATUS")
print(pd.crosstab(
    result["PO_Status"],
    result["Received_vs_Ordered"]
))

print("\nREJECTED QUANTITY STATISTICS")
print(result["Rejected"].describe())

print("\nREJECTED QUANTITY BY PROCUREMENT STATUS")
print(
    result.groupby("PO_Status")["Rejected"]
    .agg(["count", "sum", "mean", "max"])
)

print("\nCLOSED ORDERS WITH RECEIVED = ORDERED AND REJECTED > 0")

examples = result[
    (result["PO_Status"].str.strip().str.lower() == "closed") &
    (result["Received"] == result["Ordered"]) &
    (result["Rejected"] > 0)
]

print(
    examples[
        ["PO_Line_ID", "Ordered", "Received", "Rejected"]
    ].head(15).to_string(index=False)
)

print("\nInvestigation completed.")
