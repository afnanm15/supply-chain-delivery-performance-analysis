
import pandas as pd

input_file = r"C:\Users\user\OneDrive\Documents\Data Analyst\Projects\Supply_Chain_Analytics\Dataset\cleaned\Supply_Chain_Procurement_Cleaned_v3.xlsx"

output_file = r"C:\Users\user\OneDrive\Documents\Data Analyst\Projects\Supply_Chain_Analytics\Dataset\cleaned\Supply_Chain_Procurement_Cleaned_v4.xlsx"

sheets = pd.read_excel(input_file, sheet_name=None)

for sheet_name in ["Procurement_H1", "Procurement_H2"]:

    df = sheets[sheet_name].copy()

    df["PO_Status"] = (
        df["PO_Status"].str.strip().str.title()
    )

    sheets[sheet_name] = df

    print("\n", sheet_name)
    print(df["PO_Status"].value_counts())

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:

    for sheet_name, df in sheets.items():
        df.to_excel(writer, sheet_name=sheet_name, index=False)

print("\nPO STATUS STANDARDIZATION COMPLETED")
print("New workbook:", output_file)

