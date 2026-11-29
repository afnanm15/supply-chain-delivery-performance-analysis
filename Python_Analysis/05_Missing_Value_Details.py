
import pandas as pd

file_path = r"C:\Users\user\OneDrive\Documents\Data Analyst\Projects\Supply_Chain_Analytics\Dataset\raw\Supply_Chain_Procurement.xlsx"

print("=" * 60)
print("MISSING VALUE DETAIL INVESTIGATION")
print("=" * 60)

# Check missing Payment Terms
for sheet in ["Procurement_H1", "Procurement_H2"]:

    df = pd.read_excel(file_path, sheet_name=sheet)

    missing = df[df["Payment_Terms"].isna()].copy()

    print(f"\n{sheet} - MISSING PAYMENT TERMS")
    print("-" * 50)

    missing["Excel_Row"] = missing.index + 2

    print(missing[
        ["Excel_Row", "PO_Line_ID", "PO_ID",
         "Supplier_ID", "Payment_Terms", "PO_Status"]
    ].to_string(index=False))


# Check missing Delivery Dates
df = pd.read_excel(
    file_path,
    sheet_name="Logistics_Shipments"
)

missing = df[df["Actual_Delivery_Date"].isna()].copy()

print("\nLOGISTICS - MISSING DELIVERY DATES")
print("-" * 50)

missing["Excel_Row"] = missing.index + 2

print(missing[
    ["Excel_Row", "Shipment_ID", "PO_Line_ID",
     "Dispatch_Date", "Shipment_Status",
     "Actual_Delivery_Date"]
].to_string(index=False))

print("\nShipment status breakdown:")
print(missing["Shipment_Status"].value_counts(dropna=False))

print("\nInvestigation completed.")
