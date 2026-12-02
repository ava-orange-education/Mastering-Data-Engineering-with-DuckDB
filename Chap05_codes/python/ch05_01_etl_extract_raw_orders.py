import duckdb
import json

data = [
    {"order_id": 1, "customer_email": "alice@example.com", "region": "us", "amount": 250.75, "order_date": "2025-01-15", "status": "COMPLETED"},
    {"order_id": 2, "customer_email": "bob@example.com",   "region": "ca", "amount": 150.00, "order_date": "2025-01-16", "status": "COMPLETED"},
    {"order_id": 3, "customer_email": "carol@example.com", "region": "uk", "amount": 320.40, "order_date": "2025-01-17", "status": "PENDING"}
]

with open("raw_orders.json", "w") as f:
    json.dump(data, f)

con = duckdb.connect()
con.execute("CREATE TABLE raw_orders AS SELECT * FROM read_json_auto('raw_orders.json')")

print("Raw orders:")
print(con.execute("SELECT * FROM raw_orders").fetchdf())
