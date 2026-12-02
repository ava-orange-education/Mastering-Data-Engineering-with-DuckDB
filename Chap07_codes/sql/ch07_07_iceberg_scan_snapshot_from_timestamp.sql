-- Or select the snapshot that was current at a given point in time
SELECT count(*)
FROM iceberg_scan('data/lineitem_table', snapshot_from_timestamp = TIMESTAMP '2023-02-15 15:08:00');
