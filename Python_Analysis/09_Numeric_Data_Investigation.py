
import pandas as pd

file_path = r"C:\Users\user\OneDrive\Documents\Data Analyst\Projects\Supply_Chain_Analytics\Dataset\raw\Supply_Chain_Procurement.xlsx"

sheets_to_check = ["Procurement_H1", "Procurement_H2"]

columns_to_check = [
    "Contract_Unit_Price_INR",
    "Actual_Unit_Price_INR"
]

for sheet_name in sheets_to_check:

    df = pd.read_excel(file_path, sheet_name=sheet_name)

    print("\n" + "=" * 60)
    print("SHEET:", sheet_name)
    print("=" * 60)

    for column in columns_to_check:

        print("\nCOLUMN:", column)
        print("-" * 40)

        # Convert values temporarily to numeric for investigation
        numeric_values = pd.to_numeric(
            df[column],
            errors="coerce"
        )

        # Values that exist but could not be converted
        invalid_values = df[
            df[column].notna() & numeric_values.isna()
        ][column]

        print("Original data type:", df[column].dtype)
        print("Total records:", len(df))
        print("Missing values:", df[column].isna().sum())
        print("Successfully converted:", numeric_values.notna().sum())
        print("Invalid non-numeric values:", len(invalid_values))

        if len(invalid_values) > 0:
            print("\nExamples of invalid values:")
            print(invalid_values.value_counts().head(10))

        print("\nSample values:")
        print(df[column].dropna().head(10).tolist())

print("\nNumeric data investigation completed.")
