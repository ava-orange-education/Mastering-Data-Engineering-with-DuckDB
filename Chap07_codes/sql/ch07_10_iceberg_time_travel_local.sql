SELECT *
FROM iceberg_scan(
  'data/iceberg/orders',
  snapshot_from_id = 'your_snapshot_id'
);
