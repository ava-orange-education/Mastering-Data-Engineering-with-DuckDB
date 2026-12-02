con.execute("""
    COPY df TO 'flat_orders.json' (FORMAT 'json', ARRAY false)
""")

with open('flat_orders.json', 'r') as f:
    print(f.read())
