COPY orders TO 's3://my-data-lake/orders_partitioned' (
    FORMAT PARQUET,
    PARTITION_BY (region),
    APPEND);
