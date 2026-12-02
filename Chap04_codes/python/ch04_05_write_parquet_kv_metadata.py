import pyarrow.parquet as pq
import duckdb

con = duckdb.connect()
con.execute("""
CREATE TABLE test AS
SELECT 1 AS order_id, 'US' AS origin_country, 'CA' AS destination_country, 5.2 AS weight_kg, 'FedEx' AS carrier
""")

con.execute("""
COPY test TO 'test_with_metadata.parquet' (
    FORMAT PARQUET,
    COMPRESSION 'zstd',
    KV_METADATA {
        order_id: 'Unique identifier for each shipment',
        origin_country: '2-letter ISO origin country code',
        destination_country: '2-letter ISO destination country code',
        weight_kg: 'Weight of the shipment in kilograms',
        carrier: 'Name of the carrier handling the shipment'
    }
);
""")

pq_file = pq.ParquetFile("test_with_metadata.parquet")
metadata = pq_file.metadata.metadata
kv_metadata = {k.decode(): v.decode() for k, v in metadata.items()}

print("Custom KV Metadata:")
print(kv_metadata)

# Custom KV Metadata:
# {'weight_kg': 'Weight of the shipment in kilograms', 'destination_country': '2-letter ISO destination country code', 'carrier': 'Name of the carrier handling the shipment', 'origin_country': '2-letter ISO origin country code', 'order_id': 'Unique identifier for each shipment'}
