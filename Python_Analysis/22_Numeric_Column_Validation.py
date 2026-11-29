
import pandas as pd

file_path = r"C:\Users\user\OneDrive\Documents\Data Analyst\Projects\Supply_Chain_Analytics\Dataset\cleaned\Supply_Chain_Procurement_Cleaned_v4.xlsx"

# Numeric columns to validate in each sheet
numeric_columns = {
    "Procurement_H1": [
        "Contract_Unit_Price_INR",
        "Actual_Unit_Price_INR"
    ],
    "Procurement_H2": [
        "Contract_Unit_Price_INR",
        "Actual_Unit_Price_INR"
    ],
    "Supplier_Risk_Rating": [
        "Supplier_Rating",
        "Quality_Score",
        "Delivery_Score",
        "Financial_Stability_Score"
    ],
    "Product_Master": [
        "Unit_Weight_Kg",
        "Standard_Cost_INR"
    ],
    "Warehouse_Master": [
        "Capacity_Tonnes"
    ],
    "Quantity_Log": [
        "Quantity"
    ],
    "Logistics_Shipments": [
        "Distance_KM",
        "Freight_Cost_INR"
    ],
    "Carrier_Master": [
        "SLA_On_Time_Target",
        "Contract_Rate_Index"
    ],
    "Procurement_Targets": [
        "Jan", "Feb", "Mar", "Apr", "May", "Jun",
        "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
    ]
}

print("=" * 70)
print("NUMERIC COLUMN VALIDATION")
print("=" * 70)

for sheet_name, columns in numeric_columns.items():

    df = pd.read_excel(file_path, sheet_name=sheet_name)

    print("\n" + "=" * 60)
    print("SHEET:", sheet_name)
    print("=" * 60)

    for column in columns:

        values = df[column]

        converted = pd.to_numeric(
            values,
            errors="coerce"
        )

        invalid = values.notna() & converted.isna()

        print("\nCOLUMN:", column)
        print("Data type:", values.dtype)
        print("Total records:", len(values))
        print("Missing values:", values.isna().sum())
        print("Invalid text values:", invalid.sum())
        print("Zero values:", (converted == 0).sum())
        print("Negative values:", (converted < 0).sum())

        if converted.notna().any():
            print("Minimum:", converted.min())
            print("Maximum:", converted.max())

        if invalid.any():
            print("Invalid examples:")
            print(values[invalid].head(10).tolist())

print("\nNUMERIC VALIDATION COMPLETED")

