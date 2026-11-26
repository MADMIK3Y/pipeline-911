
import csv
from pathlib import Path

# Find the project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent
CSV_FILE = PROJECT_DIR / "data" / "sales.csv"

# Read the sales data
with open(CSV_FILE, newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:        
        row["sale_id"] = int(row["sale_id"])        
        row["quantity"] = int(row["quantity"])        
        row["unit_price"] = float(row["unit_price"])        
        print(row)



