CREATE OR REPLACE TABLE customer_data.customers_quarantine AS
SELECT *, CURRENT_TIMESTAMP AS flagged_at
FROM customer_data.customers_transformed
WHERE total_spent < 0 OR age NOT BETWEEN 18 AND 100;
