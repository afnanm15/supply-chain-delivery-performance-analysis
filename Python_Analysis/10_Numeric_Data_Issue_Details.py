
import pandas as pd

file_path = r"C:\Users\user\OneDrive\Documents\Data Analyst\Projects\Supply_Chain_Analytics\Dataset\raw\Supply_Chain_Procurement.xlsx"

for sheet_name in ["Procurement_H1", "Procurement_H2"]:

    df = pd.read_excel(file_path, sheet_name=sheet_name)

    # Find values that cannot be converted directly to numbers
    numeric_values = pd.to_numeric(
        df["Actual_Unit_Price_INR"],
        errors="coerce"
    )

    invalid_rows = df[
        df["Actual_Unit_Price_INR"].notna()
        & numeric_values.isna()
    ]

    print("\n" + "=" * 60)
    print("SHEET:", sheet_name)
    print("=" * 60)

    if len(invalid_rows) > 0:

        print(
            invalid_rows[
                [
                    "PO_Line_ID",
                    "PO_ID",
                    "Supplier_ID",
                    "Contract_Unit_Price_INR",
                    "Actual_Unit_Price_INR"
                ]
            ].to_string(index=False)
        )

        print("\nExcel row numbers:")

        for index in invalid_rows.index:
            print(index + 2)

print("\nInvestigation completed.")

