INSTALL httpfs;
INSTALL iceberg;
INSTALL aws;
LOAD httpfs;
LOAD iceberg;
LOAD aws;
-- load AWS credentials from your environment/config (if supported in your setup)
CALL load_aws_credentials();
-- Explicitly set region
SET s3_region = 'us-east-1';
-- Verify credentials loaded
SELECT 
    current_setting('s3_region') AS region;
-- Scan iceberg metadata
SELECT *
FROM iceberg_scan(
  's3://athena-elizatr/iceberg_tables/test_table_1/' ||
  'metadata/00000-a44ba00c-1a7c-48a2-ba9b-50a871485511.metadata.json'
);
