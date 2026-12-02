# Start by installing the required packages:

!pip install duckdb

# Once installation is successful test using a basic sql select 
import duckdb
import pandas as pd

df = duckdb.sql("SELECT 42 AS answer").df()
print(df)
