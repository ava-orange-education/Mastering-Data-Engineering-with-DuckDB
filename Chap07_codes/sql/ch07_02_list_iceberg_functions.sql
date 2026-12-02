SELECT function_name, function_type
FROM duckdb_functions()
WHERE function_name LIKE 'iceberg%';
