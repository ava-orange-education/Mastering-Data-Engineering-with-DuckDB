con.execute("""
CREATE TABLE secure_orders AS
SELECT
    order_id,
    SHA256(customer_email) AS hashed_email,
    UPPER(region) AS region,
    amount,
    order_date
FROM raw_orders
WHERE status = 'COMPLETED';
""")

print("\nSecure orders (completed only, hashed encrypted):")
print(con.execute("SELECT * FROM secure_orders").fetchdf())
