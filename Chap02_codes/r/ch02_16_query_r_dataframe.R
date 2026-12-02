df <- data.frame(id = 1:3, name = c("Alice", "Bob", "Carol"))

# Register the data frame as a table
duckdb::duckdb_register(con, "people", df)

# Run a query against the registered table
result <- dbGetQuery(con, "SELECT * FROM people WHERE id > 1")
print(result)
