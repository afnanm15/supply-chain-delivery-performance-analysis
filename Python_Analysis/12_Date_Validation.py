
import pandas as pd

file_path = r"C:\Users\user\OneDrive\Documents\Data Analyst\Projects\Supply_Chain_Analytics\Dataset\raw\Supply_Chain_Procurement.xlsx"

print("=" * 65)
print("DATE VALIDATION INVESTIGATION")
print("=" * 65)

# 1. Check procurement dates
for sheet_name in ["Procurement_H1", "Procurement_H2"]:

    df = pd.read_excel(file_path, sheet_name=sheet_name)

    print("\nSHEET:", sheet_name)
    print("-" * 50)

    for column in ["Order_Date", "Promised_Date"]:

        dates = pd.to_datetime(df[column], errors="coerce")

        invalid = df[df[column].notna() & dates.isna()]

        print("\nColumn:", column)
        print("Original data type:", df[column].dtype)
        print("Missing dates:", df[column].isna().sum())
        print("Invalid dates:", len(invalid))

    # Check promised date before order date
    order_dates = pd.to_datetime(df["Order_Date"], errors="coerce")
    promised_dates = pd.to_datetime(df["Promised_Date"], errors="coerce")

    invalid_sequence = df[
        order_dates.notna()
        & promised_dates.notna()
        & (promised_dates < order_dates)
    ]

    print("\nPromised dates before order dates:", len(invalid_sequence))

    if len(invalid_sequence) > 0:
        print(
            invalid_sequence[
                ["PO_Line_ID", "Order_Date", "Promised_Date"]
            ].to_string(index=False)
        )

# 2. Check logistics dates
df = pd.read_excel(file_path, sheet_name="Logistics_Shipments")

print("\n" + "=" * 65)
print("LOGISTICS SHIPMENTS")
print("=" * 65)

for column in ["Dispatch_Date", "Actual_Delivery_Date"]:

    dates = pd.to_datetime(df[column], errors="coerce")

    invalid = df[df[column].notna() & dates.isna()]

    print("\nColumn:", column)
    print("Original data type:", df[column].dtype)
    print("Missing dates:", df[column].isna().sum())
    print("Invalid dates:", len(invalid))

# Check delivery before dispatch
dispatch_dates = pd.to_datetime(df["Dispatch_Date"], errors="coerce")
delivery_dates = pd.to_datetime(df["Actual_Delivery_Date"], errors="coerce")

invalid_sequence = df[
    dispatch_dates.notna()
    & delivery_dates.notna()
    & (delivery_dates < dispatch_dates)
]

print("\nDelivery dates before dispatch dates:", len(invalid_sequence))

if len(invalid_sequence) > 0:
    print(
        invalid_sequence[
            [
                "Shipment_ID",
                "PO_Line_ID",
                "Dispatch_Date",
                "Actual_Delivery_Date",
                "Shipment_Status"
            ]
        ].to_string(index=False)
    )

print("\nDate validation investigation completed.")

