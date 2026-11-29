
import pandas as pd

file_path = (
    r"Dataset\cleaned\Supply_Chain_Procurement_Cleaned_v4.xlsx"
)

date_columns = {
    "Supplier_Master": ["Contract_Start", "Contract_End"],
    "Supplier_Risk_Rating": ["Last_Assessment_Date"]
}

excel_file = pd.ExcelFile(file_path)

for sheet, columns in date_columns.items():
    df = pd.read_excel(file_path, sheet_name=sheet)

    print("\n" + "=" * 60)
    print(f"SHEET: {sheet}")
    print("=" * 60)

    for column in columns:
        print(f"\nColumn: {column}")
        print("Data type:", df[column].dtype)
        print("Missing values:", df[column].isna().sum())

        dates = pd.to_datetime(df[column], errors="coerce")

        invalid = df[column].notna() & dates.isna()

        print("Invalid dates:", invalid.sum())

        if dates.notna().any():
            print("Earliest date:", dates.min())
            print("Latest date:", dates.max())

    if sheet == "Supplier_Master":
        start = pd.to_datetime(df["Contract_Start"], errors="coerce")
        end = pd.to_datetime(df["Contract_End"], errors="coerce")

        invalid_sequence = (start > end).sum()

        print("\nContract end before contract start:", invalid_sequence)

print("\nDate validation completed.")
