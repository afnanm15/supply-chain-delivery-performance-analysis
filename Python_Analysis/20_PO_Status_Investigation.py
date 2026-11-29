
import pandas as pd

file_path = r"C:\Users\user\OneDrive\Documents\Data Analyst\Projects\Supply_Chain_Analytics\Dataset\raw\Supply_Chain_Procurement.xlsx"

for sheet_name in ["Procurement_H1", "Procurement_H2"]:

    df = pd.read_excel(file_path, sheet_name=sheet_name)

    print("\n" + "=" * 60)
    print("SHEET:", sheet_name)
    print("=" * 60)

    print("\nOriginal PO Status Values:")
    print(df["PO_Status"].value_counts(dropna=False))

    print("\nStandardized PO Status Values:")
    print(
        df["PO_Status"]
        .str.strip()
        .str.title()
        .value_counts(dropna=False)
    )

print("\nPO Status investigation completed.")
