
import pandas as pd

file_path = r"Dataset\cleaned\Supply_Chain_Procurement_Cleaned_v4.xlsx"

# Load required sheets
proc_h1 = pd.read_excel(file_path, sheet_name="Procurement_H1")
proc_h2 = pd.read_excel(file_path, sheet_name="Procurement_H2")

procurement = pd.concat([proc_h1, proc_h2], ignore_index=True)

quantity = pd.read_excel(file_path, sheet_name="Quantity_Log")
shipments = pd.read_excel(file_path, sheet_name="Logistics_Shipments")

suppliers = pd.read_excel(file_path, sheet_name="Supplier_Master")
products = pd.read_excel(file_path, sheet_name="Product_Master")
warehouses = pd.read_excel(file_path, sheet_name="Warehouse_Master")
buyers = pd.read_excel(file_path, sheet_name="Buyer_Master")
carriers = pd.read_excel(file_path, sheet_name="Carrier_Master")

print("=" * 65)
print("FOREIGN KEY VALIDATION")
print("=" * 65)

def check_relationship(child_df, child_column, parent_df, parent_column, relationship):
    child_ids = set(child_df[child_column].dropna())
    parent_ids = set(parent_df[parent_column].dropna())

    missing_ids = child_ids - parent_ids

    print(f"\n{relationship}")
    print("Unique IDs in transaction table:", len(child_ids))
    print("Unique IDs in master table:", len(parent_ids))
    print("Unmatched IDs:", len(missing_ids))

    if missing_ids:
        print("Unmatched values:", sorted(missing_ids))
    else:
        print("Result: PASS")


# Procurement relationships
check_relationship(procurement, "Supplier_ID", suppliers, "Supplier_ID",
                   "Supplier_ID -> Supplier_Master")

check_relationship(procurement, "Product_ID", products, "Product_ID",
                   "Product_ID -> Product_Master")

check_relationship(procurement, "Warehouse_ID", warehouses, "Warehouse_ID",
                   "Warehouse_ID -> Warehouse_Master")

check_relationship(procurement, "Buyer_ID", buyers, "Buyer_ID",
                   "Buyer_ID -> Buyer_Master")

# Quantity and shipment relationships
check_relationship(quantity, "PO_Line_ID", procurement, "PO_Line_ID",
                   "Quantity_Log -> Procurement")

check_relationship(shipments, "PO_Line_ID", procurement, "PO_Line_ID",
                   "Logistics_Shipments -> Procurement")

# Shipment master relationships
check_relationship(shipments, "Destination_Warehouse_ID",
                   warehouses, "Warehouse_ID",
                   "Destination_Warehouse_ID -> Warehouse_Master")

check_relationship(shipments, "Carrier_ID", carriers, "Carrier_ID",
                   "Carrier_ID -> Carrier_Master")


# Check duplicate primary keys in master tables
print("\n" + "=" * 65)
print("MASTER TABLE PRIMARY KEY VALIDATION")
print("=" * 65)

master_tables = {
    "Supplier_Master": (suppliers, "Supplier_ID"),
    "Product_Master": (products, "Product_ID"),
    "Warehouse_Master": (warehouses, "Warehouse_ID"),
    "Buyer_Master": (buyers, "Buyer_ID"),
    "Carrier_Master": (carriers, "Carrier_ID")
}

for table_name, (df, key) in master_tables.items():
    duplicates = df[key].duplicated().sum()

    print(f"\n{table_name}")
    print("Duplicate primary keys:", duplicates)
    print("Result:", "PASS" if duplicates == 0 else "CHECK")

print("\nForeign key validation completed.")

