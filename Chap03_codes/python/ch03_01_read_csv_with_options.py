import duckdb

df = duckdb.sql("""
    SELECT * FROM read_csv(
        'ratings.csv',
        header = TRUE,
        delim = ',',
        columns = {'userID': 'INT', 'animeID': 'INT', 'rating': 'INT'},
        ignore_errors = TRUE
    )
    LIMIT 10;
""").fetchdf()
df
print(df.shape)
