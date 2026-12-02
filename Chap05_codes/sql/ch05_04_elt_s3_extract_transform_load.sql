-- Step 1: Extract and Load -- raw data is already available in S3
-- DuckDB reads directly from S3 without local download
-- Load the httpfs extension so DuckDB can read directly from S3 
INSTALL httpfs; 
LOAD httpfs;

CREATE TABLE raw_orders AS 
SELECT * FROM read_parquet('s3://data/raw/orders/*.parquet');

CREATE TABLE region_lookup AS 
SELECT * FROM read_parquet('s3://data/reference/regions/world_zip.parquet');

-- Step 2: Transform -- join and clean the data
CREATE TABLE enriched_orders AS
SELECT 
    o.order_id,
    o.customer_id,
    r.region_name,
    o.amount,
    o.order_date
FROM raw_orders o
LEFT JOIN region_lookup r
ON o.region_code = r.region_code
WHERE o.status = 'COMPLETED';

-- Step 3: Load -- write the transformed dataset back to S3
COPY enriched_orders 
TO 's3://data/analytics/enriched_orders.parquet' 
(FORMAT PARQUET);
