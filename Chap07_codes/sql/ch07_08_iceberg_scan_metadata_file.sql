SELECT *
FROM iceberg_scan(
  'data/iceberg/orders/metadata/v1.metadata.json'
);
