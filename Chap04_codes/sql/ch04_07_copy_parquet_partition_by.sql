COPY ( 
SELECT *, 
EXTRACT(YEAR FROM order_date) AS year 
FROM orders ) TO 'output/partitioned_file' (FORMAT PARQUET, PARTITION_BY (region, year));
