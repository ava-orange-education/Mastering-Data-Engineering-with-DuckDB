ATTACH 'your-aws-account-id' AS glue_catalog (
    TYPE iceberg,
    ENDPOINT 'glue.us-east-1.amazonaws.com/iceberg',
    AUTHORIZATION_TYPE 'sigv4'
);
-- Verify the attachment before querying 
SHOW ALL TABLES;
-- Query a table by fully qualified name
SELECT * FROM glue_catalog.iceberg_test.test_table_1 LIMIT 10;
