COPY (
    SELECT customer_id, SUM(total_amount) AS total_spent
    FROM orders
    WHERE order_date >= '2025-10-01'
    GROUP BY customer_id
) TO 'output/high_value_customers.parquet'
(FORMAT PARQUET, COMPRESSION 'zstd');
