        print("Writing partitioned parquet files...")
        local_path = f"./local_output/{output_prefix}"

        conn.execute(f"""
        COPY (
            SELECT * FROM customer_data.customers_transformed
        ) TO '{local_path}' (
            FORMAT PARQUET,
            PARTITION_BY (partition_year, partition_month),
            OVERWRITE_OR_IGNORE true
        );
        """)
        print(f"Successfully wrote partitioned parquet files to {local_path}")

        print("\n=== Customer Analytics Summary ===")
        analytics_queries = [
            ("Total Customers by Registration Year", "SELECT partition_year, COUNT(*) as customer_count FROM customer_data.customers_transformed GROUP BY partition_year ORDER BY partition_year"),
            ("Monthly Registration Distribution", "SELECT partition_year, partition_month, COUNT(*) as customer_count FROM customer_data.customers_transformed GROUP BY partition_year, partition_month ORDER BY partition_year, partition_month"),
            ("Customer Segment Distribution", "SELECT customer_segment, COUNT(*) as count, ROUND(AVG(total_spent), 2) as avg_spent FROM customer_data.customers_transformed GROUP BY customer_segment ORDER BY avg_spent DESC")
        ]

        for title, query in analytics_queries:
            print(f"\n{title}:")
            print(conn.execute(query).df().to_string(index=False))

    finally:
        conn.close()

    print(f"\nCustomer data processing completed successfully!")
    print(f"Local output: {local_path}")
