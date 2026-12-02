SELECT *
FROM customer_data.customers_transformed
WHERE total_spent < 0 OR age NOT BETWEEN 18 AND 100;
