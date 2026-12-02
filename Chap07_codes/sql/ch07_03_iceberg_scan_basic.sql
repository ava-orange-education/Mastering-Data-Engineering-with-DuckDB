-- Scanning a local folder
SELECT count(*) FROM iceberg_scan('data/lineitem_table', allow_moved_paths = true);
-- Scanning a specific metadata file in the cloud
SELECT * FROM iceberg_scan('s3://my_bucket/table/metadata/v1.metadata.json');
