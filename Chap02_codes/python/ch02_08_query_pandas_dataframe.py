#You can also use Pandas DataFrames directly:
my_df = pd.DataFrame({'x': [1, 2, 3]})
duckdb.sql("SELECT * FROM my_df").show()
