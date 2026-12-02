import duckdb
import pandas as pd

df = pd.DataFrame({
    "order_id": [101, 102, 103],
    "customer": ["Alice", "Bob", "Charlie"],
    "amount": [250.75, 150.00, 320.40]
})

con = duckdb.connect()
con.execute("""
    COPY df TO 'flat_orders.json' (FORMAT 'json', ARRAY true)
""")

with open('flat_orders.json', 'r') as f:
    print(f.read())
