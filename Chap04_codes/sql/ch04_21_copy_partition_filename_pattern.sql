COPY (
    SELECT *, EXTRACT(YEAR FROM order_date) AS year
    FROM orders) TO 'output/yearly_orders' (PARTITION_BY (year), FORMAT PARQUET, OVERWRITE_OR_IGNORE, FILENAME_PATTERN 'orders_{i}');
