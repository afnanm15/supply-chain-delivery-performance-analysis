
import pandas as pd

file_path = r"C:\Users\user\OneDrive\Documents\Data Analyst\Projects\Supply_Chain_Analytics\Dataset\raw\Supply_Chain_Procurement.xlsx"

# Load procurement sheets
h1 = pd.read_excel(file_path, sheet_name="Procurement_H1")
h2 = pd.read_excel(file_path, sheet_name="Procurement_H2")

# Combine and remove exact duplicate rows for investigation
procurement = pd.concat([h1, h2], ignore_index=True)
procurement = procurement.drop_duplicates()

# Normalize status capitalization temporarily
procurement["PO_Status"] = (
    procurement["PO_Status"].str.strip().str.title()
)

# Load quantity data
quantity = pd.read_excel(
    file_path,
    sheet_name="Quantity_Log"
)

quantity["Quantity_Type"] = (
    quantity["Quantity_Type"].str.strip().str.title()
)

# Reshape quantity records
pivot = quantity.pivot(
    index="PO_Line_ID",
    columns="Quantity_Type",
    values="Quantity"
).reset_index()

# Join procurement status
result = pivot.merge(
    procurement[["PO_Line_ID", "PO_Status"]],
    on="PO_Line_ID",
    how="left",
    validate="one_to_one"
)

print("=" * 65)
print("ZERO QUANTITY INVESTIGATION")
print("=" * 65)

# Zero quantities by category
print("\nZERO QUANTITIES BY CATEGORY")

for column in ["Ordered", "Received", "Rejected"]:
    print(column, ":", (result[column] == 0).sum())

# Zero quantities by procurement status
print("\nZERO QUANTITIES BY PROCUREMENT STATUS")

for column in ["Ordered", "Received", "Rejected"]:
    print("\n", column)
    print(
        result[result[column] == 0]["PO_Status"]
        .value_counts(dropna=False)
    )

# Records where both received and rejected are zero
zero_received_rejected = result[
    (result["Received"] == 0) &
    (result["Rejected"] == 0)
]

print("\nZERO RECEIVED AND ZERO REJECTED")
print("Total records:", len(zero_received_rejected))

print(
    zero_received_rejected[
        ["PO_Line_ID", "Ordered", "Received", "Rejected", "PO_Status"]
    ].to_string(index=False)
)

print("\nInvestigation completed.")

