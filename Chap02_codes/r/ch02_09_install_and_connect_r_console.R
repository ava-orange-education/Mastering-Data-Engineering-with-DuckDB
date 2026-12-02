install.packages("duckdb")
library(duckdb)
con <- dbConnect(duckdb::duckdb(), dbdir = ":memory:")
dbGetQuery(con, "SELECT 1 + 1 AS total")
