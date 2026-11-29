
import pandas as pd

input_file = r"C:\Users\user\OneDrive\Documents\Data Analyst\Projects\Supply_Chain_Analytics\Dataset\cleaned\Supply_Chain_Procurement_Cleaned.xlsx"

output_file = r"C:\Users\user\OneDrive\Documents\Data Analyst\Projects\Supply_Chain_Analytics\Dataset\cleaned\Supply_Chain_Procurement_Cleaned_v2.xlsx"

# Read every sheet from the existing cleaned workbook
sheets = pd.read_excel(input_file, sheet_name=None)

# Select the logistics sheet
df = sheets["Logistics_Shipments"].copy()

# Standardize shipment status
df["Shipment_Status"] = (
    df["Shipment_Status"].str.strip().str.title()
)

# Standardize transport mode
df["Transport_Mode"] = (
    df["Transport_Mode"].str.strip().str.title()
)

# Put the updated sheet back into the workbook
sheets["Logistics_Shipments"] = df

# Save all sheets into a new workbook
with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    for sheet_name, sheet_data in sheets.items():
        sheet_data.to_excel(
            writer,
            sheet_name=sheet_name,
            index=False
        )

print("CATEGORY STANDARDIZATION COMPLETED")
print("-" * 45)

print("\nShipment Status:")
print(df["Shipment_Status"].value_counts())

print("\nTransport Mode:")
print(df["Transport_Mode"].value_counts())

print("\nTotal shipment records:", len(df))
print("\nNew cleaned workbook saved successfully.")
print(output_file)

