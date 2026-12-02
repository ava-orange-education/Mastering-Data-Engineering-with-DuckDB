SELECT * FROM read_parquet('output/partitioned_file/**/*.parquet', hive_partitioning=true) LIMIT 5;
