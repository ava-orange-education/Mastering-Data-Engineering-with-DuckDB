import duckdb
# no server, no setup, no loading step
result = duckdb.sql("SELECT 42 AS answer, 'Hello DuckDB' AS message")
result.show()
