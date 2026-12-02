-- Export to CSV
COPY sales TO 'sales.csv' (FORMAT CSV, HEADER);

-- Export to Parquet
COPY (
SELECT * FROM read_csv_auto('sales.csv')
) TO 'sales.parquet' (FORMAT PARQUET);

-- Export to Vortex
COPY (
SELECT * FROM read_csv_auto('sales.csv')
) TO 'sales.vortex' (FORMAT VORTEX);

-- Testing CSV Performance
EXPLAIN ANALYZE SELECT SUM(revenue) FROM read_csv_auto('sales.csv');

-- Testing Parquet Performance
EXPLAIN ANALYZE SELECT SUM(revenue) FROM read_parquet('sales.parquet');

-- Testing Vortex Performance
EXPLAIN ANALYZE SELECT SUM(revenue) FROM read_vortex('sales.vortex');
