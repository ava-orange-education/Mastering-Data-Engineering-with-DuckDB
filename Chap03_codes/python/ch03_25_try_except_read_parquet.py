import duckdb
con = duckdb.connect()
try:
    df = con.execute("SELECT * FROM read_parquet('data.parquet')").fetchdf()
except duckdb.Error as e:
    print(f"Failed to read data.parquet: {e}")
