
import pandas as pd

file_path = r"C:\Users\user\OneDrive\Documents\Data Analyst\Projects\Supply_Chain_Analytics\Dataset\raw\Supply_Chain_Procurement.xlsx"

# Load procurement sheets
h1 = pd.read_excel(file_path, sheet_name="Procurement_H1")
h2 = pd.read_excel(file_path, sheet_name="Procurement_H2")

procurement = pd.concat([h1, h2], ignore_index=True)

# Load shipment data
shipments = pd.read_excel(
    file_path,
    sheet_name="Logistics_Shipments"
)

# Identify the four suspicious shipments
shipment_ids = [
    "SHP000006",
    "SHP000147",
    "SHP000605",
    "SHP001160"
]

details = shipments[
    shipments["Shipment_ID"].isin(shipment_ids)
].copy()

# Add procurement information
details = details.merge(
    procurement[
        [
            "PO_Line_ID",
            "PO_ID",
            "Order_Date",
            "Promised_Date",
            "Supplier_ID",
            "PO_Status"
        ]
    ],
    on="PO_Line_ID",
    how="left"
)

print("=" * 75)
print("DELIVERY DATE ANOMALY INVESTIGATION")
print("=" * 75)

columns = [
    "Shipment_ID",
    "PO_Line_ID",
    "PO_ID",
    "Order_Date",
    "Promised_Date",
    "Dispatch_Date",
    "Actual_Delivery_Date",
    "Supplier_ID",
    "PO_Status",
    "Shipment_Status"
]

print(details[columns].to_string(index=False))

print("\nInvestigation completed.")
