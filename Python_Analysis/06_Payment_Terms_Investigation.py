
import pandas as pd

file_path = r"C:\Users\user\OneDrive\Documents\Data Analyst\Projects\Supply_Chain_Analytics\Dataset\raw\Supply_Chain_Procurement.xlsx"

h1 = pd.read_excel(file_path, sheet_name="Procurement_H1")
h2 = pd.read_excel(file_path, sheet_name="Procurement_H2")

df = pd.concat([h1, h2], ignore_index=True)

print("=" * 60)
print("PAYMENT TERMS INVESTIGATION")
print("=" * 60)

# Find records with missing payment terms
missing = df[df["Payment_Terms"].isna()]

for index, row in missing.iterrows():

    print("\nMissing Record:")
    print("PO_Line_ID:", row["PO_Line_ID"])
    print("PO_ID:", row["PO_ID"])
    print("Supplier_ID:", row["Supplier_ID"])

    # Check other records for the same purchase order
    same_po = df[
        (df["PO_ID"] == row["PO_ID"]) &
        (df["Payment_Terms"].notna())
    ]

    print("\nOther payment terms in same PO:")
    if len(same_po) > 0:
        print(same_po[
            ["PO_Line_ID", "Payment_Terms"]
        ].to_string(index=False))
    else:
        print("No matching records found.")

    # Check payment terms used by the same supplier
    same_supplier = df[
        (df["Supplier_ID"] == row["Supplier_ID"]) &
        (df["Payment_Terms"].notna())
    ]

    print("\nSupplier payment term history:")
    print(same_supplier["Payment_Terms"].value_counts())

print("\nInvestigation completed.")
