COPY (
    SELECT order_id, customer_id, region, order_date, total_amount
    FROM orders
) TO 'output/typed_orders.parquet' (FORMAT PARQUET);
