COPY orders TO 's3://my-data-lake/orders_partitioned' (
    FORMAT PARQUET,
    COMPRESSION 'zstd',
    PARTITION_BY (region)
);
