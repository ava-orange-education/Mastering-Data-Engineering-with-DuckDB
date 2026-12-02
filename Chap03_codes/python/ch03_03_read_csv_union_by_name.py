df = duckdb.sql("""
SELECT * FROM read_csv_auto('ratings_*.csv', union_by_name=True, filename = true);
""").fetchdf()
