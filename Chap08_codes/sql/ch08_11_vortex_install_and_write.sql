-- Install and Load the Vortex Extension

INSTALL vortex;
LOAD vortex;

-- Confirm that the Vortex extension is available
SELECT extension_name, installed, loaded
FROM duckdb_extensions()
WHERE extension_name = 'vortex';


-- This creates 1 million rows of synthetic data that will be used for testing different storage formats.

CREATE TABLE sales AS 
SELECT
   i AS order_id,
   100 + i AS customer_id,
   DATE '2025-01-01' + i::INTEGER AS order_date,
   ROUND(100 + random() * 400, 2) AS revenue
FROM range(1000000) t(i);

-- This will create a file in your working directory sales.vortex:
COPY sales TO 'sales.vortex' (FORMAT VORTEX);

-- Query the Vortex File
SELECT * FROM read_vortex('sales.vortex');
