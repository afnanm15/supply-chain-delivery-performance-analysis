
import pandas as pd

file_path = r"C:\Users\user\OneDrive\Documents\Data Analyst\Projects\Supply_Chain_Analytics\Dataset\raw\Supply_Chain_Procurement.xlsx"

df = pd.read_excel(
    file_path,
    sheet_name="Logistics_Shipments"
)

print("=" * 60)
print("CATEGORY STANDARDIZATION INVESTIGATION")
print("=" * 60)

# Investigate shipment status
print("\nSHIPMENT STATUS VALUES")
print("-" * 40)

print(df["Shipment_Status"].value_counts(dropna=False))

# Investigate transport mode
print("\nTRANSPORT MODE VALUES")
print("-" * 40)

print(df["Transport_Mode"].value_counts(dropna=False))

# Compare values after ignoring capitalization
print("\nNORMALIZED SHIPMENT STATUS")
print("-" * 40)

print(df["Shipment_Status"].str.strip().str.lower().value_counts())

print("\nNORMALIZED TRANSPORT MODE")
print("-" * 40)

print(df["Transport_Mode"].str.strip().str.lower().value_counts())

print("\nInvestigation completed.")

