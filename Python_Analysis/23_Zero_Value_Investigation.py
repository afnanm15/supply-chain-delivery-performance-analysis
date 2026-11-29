
import pandas as pd

file_path = r"C:\Users\user\OneDrive\Documents\Data Analyst\Projects\Supply_Chain_Analytics\Dataset\cleaned\Supply_Chain_Procurement_Cleaned_v4.xlsx"

# 1. Investigate zero freight costs
shipments = pd.read_excel(
    file_path,
    sheet_name="Logistics_Shipments"
)

print("=" * 60)
print("ZERO FREIGHT COST INVESTIGATION")
print("=" * 60)

zero_freight = shipments[
    shipments["Freight_Cost_INR"] == 0
]

print("Zero freight records:", len(zero_freight))

print("\nBy shipment status:")
print(zero_freight["Shipment_Status"].value_counts())

print("\nZero freight shipment details:")
print(
    zero_freight[
        [
            "Shipment_ID",
            "PO_Line_ID",
            "Shipment_Status",
            "Transport_Mode",
            "Carrier_ID",
            "Freight_Cost_INR"
        ]
    ].to_string(index=False)
)

# 2. Investigate zero procurement target
targets = pd.read_excel(
    file_path,
    sheet_name="Procurement_Targets"
)

print("\n" + "=" * 60)
print("ZERO PROCUREMENT TARGET INVESTIGATION")
print("=" * 60)

zero_august = targets[targets["Aug"] == 0]

print("Zero August targets:", len(zero_august))

print("\nAffected product categories:")
print(
    zero_august[
        ["Product_Category", "Jul", "Aug", "Sep"]
    ].to_string(index=False)
)

print("\nInvestigation completed.")
