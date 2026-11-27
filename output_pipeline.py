
import sqlite3

with sqlite3.connect("data/sales.db") as connection:
    rows = connection.execute("""
        SELECT sale_id, product, quantity, unit_price,
               quantity * unit_price AS total
        FROM sales
        ORDER BY sale_id
    """).fetchall()

    for row in rows:
        print(row)

