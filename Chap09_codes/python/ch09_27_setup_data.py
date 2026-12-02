# setup_data.py
import duckdb

con = duckdb.connect("sales.duckdb")

con.execute("""
    CREATE TABLE IF NOT EXISTS products (
        product_id INTEGER,
        product_name VARCHAR,
        category VARCHAR,
        unit_price DECIMAL(10,2)
    )
""")

con.execute("""
    CREATE TABLE IF NOT EXISTS sales (
        sale_id INTEGER,
        product_id INTEGER,
        quantity INTEGER,
        sale_date DATE,
        region VARCHAR
    )
""")

con.execute("""
    INSERT INTO products VALUES
    (1, 'Laptop Pro', 'Electronics', 1299.99),
    (2, 'Wireless Mouse', 'Electronics', 29.99),
    (3, 'Standing Desk', 'Furniture', 549.00),
    (4, 'Monitor 27in', 'Electronics', 399.99),
    (5, 'Ergonomic Chair', 'Furniture', 449.00),
    (6, 'USB-C Hub', 'Accessories', 59.99),
    (7, 'Mechanical Keyboard', 'Accessories', 149.99),
    (8, 'Webcam HD', 'Electronics', 79.99)
""")

con.execute("""
    INSERT INTO sales VALUES
    (1, 1, 5, '2024-01-15', 'North'),
    (2, 2, 50, '2024-01-16', 'South'),
    (3, 3, 8, '2024-01-20', 'East'),
    (4, 4, 12, '2024-02-01', 'North'),
    (5, 1, 3, '2024-02-10', 'West'),
    (6, 5, 10, '2024-02-14', 'South'),
    (7, 6, 100, '2024-03-01', 'East'),
    (8, 7, 25, '2024-03-05', 'North'),
    (9, 2, 75, '2024-03-10', 'West'),
    (10, 8, 30, '2024-03-15', 'South'),
    (11, 1, 7, '2024-04-01', 'East'),
    (12, 3, 15, '2024-04-10', 'North'),
    (13, 4, 20, '2024-04-15', 'South'),
    (14, 5, 6, '2024-05-01', 'West'),
    (15, 6, 80, '2024-05-10', 'North')
""")

con.close()
print("Database created successfully.")
