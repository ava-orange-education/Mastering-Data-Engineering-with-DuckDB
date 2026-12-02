-- Writing a table to an encrypted Parquet file using the custom 256-bit key
COPY my_table 
TO 'encrypted_output.parquet' 
(ENCRYPTION_CONFIG {footer_key: 'key256'});

-- Reading the encrypted Parquet file using read_parquet() function with the same key
SELECT * 
FROM read_parquet('encrypted_output.parquet', encryption_config = {footer_key: 'key256'});
