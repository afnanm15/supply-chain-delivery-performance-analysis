
import csv
import sqlite3
from pathlib import Path

project_path = Path(
    r"C:\Users\user\OneDrive\Documents\Data Analyst\Projects\Supply_Chain_Analytics"
)

database_path = (
    project_path / "SQL_Analysis" / "supply_chain_analysis.db"
)

csv_folder = project_path / "SQL_Analysis" / "CSV_Import"

# Import in foreign-key dependency order
import_order = [
    "Supplier_Master",
    "Product_Master",
    "Warehouse_Master",
    "Buyer_Master",
    "Carrier_Master",
    "Supplier_Risk_Rating",
    "Procurement",
    "Quantity_Log",
    "Logistics_Shipments",
    "Procurement_Targets"
]

connection = sqlite3.connect(database_path)
connection.execute("PRAGMA foreign_keys = ON")

try:
    cursor = connection.cursor()

    # Check that all destination tables are empty
    for table in import_order:
        count = cursor.execute(
            f'SELECT COUNT(*) FROM "{table}"'
        ).fetchone()[0]

        if count != 0:
            raise ValueError(
                f"{table} already contains {count} records. "
                "Import stopped to avoid duplicate data."
            )

    print("Starting CSV import...\n")

    for table in import_order:
        csv_path = csv_folder / f"{table}.csv"

        with open(csv_path, "r", encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)

            csv_columns = reader.fieldnames
            table_columns = [
                row[1] for row in cursor.execute(
                    f'PRAGMA table_info("{table}")'
                ).fetchall()
            ]

            if csv_columns != table_columns:
                raise ValueError(
                    f"Column mismatch in {table}. "
                    f"CSV: {csv_columns}, Database: {table_columns}"
                )

            placeholders = ", ".join(["?"] * len(csv_columns))
            columns_sql = ", ".join(
                f'"{column}"' for column in csv_columns
            )

            insert_sql = (
                f'INSERT INTO "{table}" ({columns_sql}) '
                f'VALUES ({placeholders})'
            )

            rows = [
                tuple(value if value != "" else None for value in row.values())
                for row in reader
            ]

            cursor.executemany(insert_sql, rows)

        print(f"{table}: {len(rows)} records imported")

    # Check foreign-key integrity
    violations = cursor.execute(
        "PRAGMA foreign_key_check"
    ).fetchall()

    if violations:
        raise ValueError(f"Foreign-key violations found: {violations}")

    connection.commit()

    print("\nAll 10 tables imported successfully.")
    print("Foreign-key check: Passed")

except Exception as error:
    connection.rollback()
    print("\nImport failed. Changes rolled back.")
    print("Error:", error)

finally:
    connection.close()
