def write_to_s3(s3_bucket: str, s3_prefix: str = "processed_customer_data"):
    """Write the already-transformed customer table to S3 as partitioned Parquet"""

    conn = duckdb.connect('customer_pipeline.duckdb')

    conn.execute("INSTALL httpfs;")
    conn.execute("LOAD httpfs;")
    # Credentials configured via CREATE SECRET or the AWS CLI
    # (see "Setting Up Credentials and Secrets" later in this chapter)

    s3_path = f"s3://{s3_bucket}/{s3_prefix}"

    conn.execute(f"""
    COPY (
        SELECT * FROM customer_data.customers_transformed
    ) TO '{s3_path}' (
        FORMAT PARQUET,
        PARTITION_BY (partition_year, partition_month),
        APPEND true
    );
    """)
    print(f"Successfully wrote partitioned parquet files to {s3_path}")

    conn.close()


if __name__ == "__main__":
    process_customer_data('dlt_sample_data_run')
    write_to_s3('dlt-sample-bucket', 'processed_customer_data')
