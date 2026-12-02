--Create source external table (for existing Parquet)
CREATE EXTERNAL TABLE IF NOT EXISTS iceberg_test.source_parquet (
    record_id STRING
)
STORED AS PARQUET
LOCATION 's3://athena-elizatr/parquet_data/date=2025-01-20/';
--Verify source data
SELECT * FROM iceberg_test.source_parquet LIMIT 5;
