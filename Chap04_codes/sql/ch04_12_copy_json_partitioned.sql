COPY my_table TO 'output/my_partitioned_json' (FORMAT 'json', PARTITION_BY (region), OVERWRITE_OR_IGNORE);
