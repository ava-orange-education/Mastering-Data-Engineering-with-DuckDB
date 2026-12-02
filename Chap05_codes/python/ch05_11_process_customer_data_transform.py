def process_customer_data(output_prefix: str = "dlt_sample_data_run"):
    """Process customer data using dlt -> DuckDB -> transform -> Parquet"""

    print("Creating customer dataframe...")
    customer_df = create_customer_data()
    print(f"Created {len(customer_df)} customer records")

    print("Loading data into DuckDB using dlt...")
    pipeline = dlt.pipeline(
        pipeline_name="customer_pipeline",
        destination='duckdb',
        dataset_name="customer_data"
    )

    load_info = pipeline.run(customer_df, table_name="customers_raw")
    print(f"dlt load info: {load_info}")

    db_path = 'customer_pipeline.duckdb'
    conn = duckdb.connect(db_path)

    try:
        print("Performing data transformations...")
        conn.execute("""
        CREATE OR REPLACE TABLE customer_data.customers_transformed AS
        SELECT
            customer_id, first_name, last_name, email, age, city, state,
            registration_date, total_orders, total_spent, customer_segment,
            CASE
                WHEN age < 25 THEN 'Gen Z'
                WHEN age < 40 THEN 'Millennial'
                WHEN age < 55 THEN 'Gen X'
                ELSE 'Boomer'
            END AS age_group,
            CASE
                WHEN total_spent = 0 THEN 'No Purchase'
                WHEN total_spent < 100 THEN 'Low Value'
                WHEN total_spent < 1000 THEN 'Medium Value'
                ELSE 'High Value'
            END AS value_segment,
            ROUND(total_spent / NULLIF(total_orders, 0), 2) AS avg_order_value,
            DATE_PART('year', registration_date) AS partition_year,
            DATE_PART('month', registration_date) AS partition_month
        FROM customer_data.customers_raw
        WHERE customer_id IS NOT NULL
        """)

        transformed_df = conn.execute("SELECT * FROM customer_data.customers_transformed").df()
        print(f"Transformed {len(transformed_df)} customer records")
