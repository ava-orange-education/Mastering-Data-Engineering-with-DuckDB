import os
os.makedirs("output", exist_ok=True)

con.execute("""COPY secure_ordersTO 'output/clean_orders.parquet'(FORMAT PARQUET);""")

print("\nVerifying output file:")
print(con.execute("SELECT COUNT(*) AS row_count FROM 'output/clean_orders.parquet'").fetchdf())
