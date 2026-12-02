import duckdb
import pandas as pd
import json

# Sample dataset
nested_df = pd.DataFrame({
    "order_id": [201, 202],
    "customer": ["David", "Eva"],
    "shipping": [
        {"address": "123 Main St", "city": "Seattle", "zip": "98101"},
        {"address": "456 Oak Ave", "city": "Austin", "zip": "73301"}
    ]
})

con = duckdb.connect()

# Write nested JSON to file
con.execute("""
    COPY nested_df
    TO 'nested_orders.json'
    (FORMAT 'json', ARRAY true)
""")

with open('nested_orders.json', 'r') as f:
    json_text = f.read()

# Parse JSON and pretty-print
parsed_json = json.loads(json_text)
print(json.dumps(parsed_json, indent=2))
