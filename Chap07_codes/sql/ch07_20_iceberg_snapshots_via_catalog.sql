-- Inspect snapshot history through the attached catalog
SELECT *
FROM iceberg_snapshots(glue_catalog.iceberg_test.test_table_1)
ORDER BY timestamp_ms DESC;
