COPY (
    SELECT 
        customer_id::BIGINT,
        CAST(total_amount AS DOUBLE)
    FROM orders
) TO 'output/orders.json' (FORMAT 'json', ARRAY true);
