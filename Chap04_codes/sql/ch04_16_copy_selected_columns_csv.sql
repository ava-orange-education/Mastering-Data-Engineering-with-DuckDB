COPY (
    SELECT order_id, customer_id, order_date
    FROM orders
) TO 'output/order_summary.csv'
(FORMAT CSV, HEADER TRUE);
