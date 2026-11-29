
import pandas as pd

input_file = r"C:\Users\user\OneDrive\Documents\Data Analyst\Projects\Supply_Chain_Analytics\Dataset\cleaned\Supply_Chain_Procurement_Cleaned_v2.xlsx"

output_file = r"C:\Users\user\OneDrive\Documents\Data Analyst\Projects\Supply_Chain_Analytics\Dataset\cleaned\Supply_Chain_Procurement_Cleaned_v3.xlsx"

# Load all sheets
sheets = pd.read_excel(input_file, sheet_name=None)

# Correct actual unit prices in both procurement sheets
for sheet_name in ["Procurement_H1", "Procurement_H2"]:

    df = sheets[sheet_name].copy()

    df["Actual_Unit_Price_INR"] = pd.to_numeric(
        df["Actual_Unit_Price_INR"]
        .astype(str)
        .str.replace(",", "", regex=False),
        errors="raise"
    )

    sheets[sheet_name] = df

    print("\n", sheet_name)
    print("Data type:", df["Actual_Unit_Price_INR"].dtype)
    print("Total records:", len(df))
    print("Missing values:", df["Actual_Unit_Price_INR"].isna().sum())

# Save all sheets into a new workbook
with pd.ExcelWriter(output_file, engine="openpyxl") as writer:

    for sheet_name, df in sheets.items():
        df.to_excel(
            writer,
            sheet_name=sheet_name,
            index=False
        )

print("\nNUMERIC DATA CLEANING COMPLETED")
print("New workbook saved:")
print(output_file)

