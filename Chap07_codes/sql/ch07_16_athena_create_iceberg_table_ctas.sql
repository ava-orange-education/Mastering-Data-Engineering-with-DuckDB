-- Create Iceberg table (MANAGED)
CREATE TABLE iceberg_test.test_table_1
WITH (
    table_type = 'ICEBERG',
    format = 'PARQUET',
    location = 's3://athena-elizatr/iceberg_tables/test_table_1/',
    is_external = false
) AS
SELECT * FROM iceberg_test.source_parquet;

-- Verify Iceberg table
SELECT * FROM iceberg_test.test_table_1 LIMIT 10;
