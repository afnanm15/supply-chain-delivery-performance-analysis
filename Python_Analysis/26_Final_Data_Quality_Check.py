
import pandas as pd

file_path = r"Dataset\cleaned\Supply_Chain_Procurement_Cleaned_v4.xlsx"

expected_sheets = [
    "Procurement_H1",
    "Procurement_H2",
    "Supplier_Master",
    "Supplier_Risk_Rating",
    "Product_Master",
    "Warehouse_Master",
    "Buyer_Master",
    "Quantity_Log",
    "Logistics_Shipments",
    "Carrier_Master",
    "Procurement_Targets",
    "README"
]

print("=" * 65)
print("FINAL DATA QUALITY VALIDATION")
print("=" * 65)

# 1. Check workbook sheets
excel = pd.ExcelFile(file_path)
actual_sheets = excel.sheet_names

print("\n1. WORKBOOK SHEET VALIDATION")
print("Expected sheets:", len(expected_sheets))
print("Actual sheets:", len(actual_sheets))
print("Missing sheets:", set(expected_sheets) - set(actual_sheets))
print("Unexpected sheets:", set(actual_sheets) - set(expected_sheets))

# 2. Load procurement data
h1 = pd.read_excel(file_path, sheet_name="Procurement_H1")
h2 = pd.read_excel(file_path, sheet_name="Procurement_H2")

procurement = pd.concat([h1, h2], ignore_index=True)

print("\n2. PROCUREMENT RECORD VALIDATION")
print("H1 records:", len(h1))
print("H2 records:", len(h2))
print("Total records:", len(procurement))
print("Unique PO_Line_IDs:", procurement["PO_Line_ID"].nunique())
print("Duplicate PO_Line_IDs:", procurement["PO_Line_ID"].duplicated().sum())

# 3. Check exact duplicate rows in all data sheets
print("\n3. EXACT DUPLICATE ROW VALIDATION")

data_sheets = [s for s in expected_sheets if s != "README"]

for sheet in data_sheets:
    df = pd.read_excel(file_path, sheet_name=sheet)
    duplicates = df.duplicated().sum()

    print(f"{sheet}: {duplicates} exact duplicate rows")

# 4. Check expected missing values
print("\n4. MISSING VALUE VALIDATION")

for sheet in ["Procurement_H1", "Procurement_H2"]:
    df = pd.read_excel(file_path, sheet_name=sheet)
    print(f"\n{sheet}")
    print(df.isna().sum()[df.isna().sum() > 0])

shipments = pd.read_excel(file_path, sheet_name="Logistics_Shipments")

print("\nLogistics_Shipments")
print(shipments.isna().sum()[shipments.isna().sum() > 0])

# 5. Check procurement status counts
print("\n5. PROCUREMENT STATUS VALIDATION")

print(
    procurement["PO_Status"]
    .value_counts(dropna=False)
)

# 6. Check important data types
print("\n6. DATA TYPE VALIDATION")

checks = {
    "Procurement_H1": [
        "Order_Date",
        "Promised_Date",
        "Contract_Unit_Price_INR",
        "Actual_Unit_Price_INR"
    ],
    "Supplier_Master": [
        "Contract_Start",
        "Contract_End"
    ],
    "Supplier_Risk_Rating": [
        "Last_Assessment_Date"
    ],
    "Logistics_Shipments": [
        "Dispatch_Date",
        "Actual_Delivery_Date",
        "Distance_KM",
        "Freight_Cost_INR"
    ],
    "Quantity_Log": ["Quantity"]
}

for sheet, columns in checks.items():
    df = pd.read_excel(file_path, sheet_name=sheet)

    print(f"\n{sheet}")
    for column in columns:
        print(f"{column}: {df[column].dtype}")

print("\n" + "=" * 65)
print("FINAL VALIDATION SCRIPT COMPLETED")
print("=" * 65)
