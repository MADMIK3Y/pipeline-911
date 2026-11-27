

import csv
import sqlite3
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
CSV_FILE = PROJECT_DIR / "data" / "sales.csv"
DB_FILE = PROJECT_DIR / "data" / "sales.db"

# Connect to our database
connection = sqlite3.connect(DB_FILE)
cursor = connection.cursor()

# Create the table if it doesn't exist
cursor.execute("""
    CREATE TABLE IF NOT EXISTS sales (
        sale_id INTEGER PRIMARY KEY,
        sale_date TEXT NOT NULL,
        product TEXT NOT NULL,
        quantity INTEGER NOT NULL,
        unit_price REAL NOT NULL
    )
""")

# Read and load the CSV
with open(CSV_FILE, newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        sale_id = int(row["sale_id"])
        quantity = int(row["quantity"])
        unit_price = float(row["unit_price"])

        cursor.execute("""
            INSERT OR IGNORE INTO sales
            (sale_id, sale_date, product, quantity, unit_price)
            VALUES (?, ?, ?, ?, ?)
        """, (
            sale_id,
            row["sale_date"],
            row["product"],
            quantity,
            unit_price
        ))

connection.commit()

# Check how many records were loaded
cursor.execute("SELECT COUNT(*) FROM sales")
count = cursor.fetchone()[0]

print(f"Database contains {count} sales records.")

connection.close()





