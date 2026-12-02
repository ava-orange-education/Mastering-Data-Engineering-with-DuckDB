library(duckdb)

# Create an in-memory DuckDB connection
con <- dbConnect(duckdb::duckdb(), dbdir = ":memory:")
