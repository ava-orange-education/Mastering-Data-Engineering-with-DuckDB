-- Take a snapshot_id from the iceberg_snapshots output shown earlier, snapshot_from_id is a UBIGINT

SELECT count(*)
FROM iceberg_scan('data/lineitem_table', snapshot_from_id = 7635660646343998149);
