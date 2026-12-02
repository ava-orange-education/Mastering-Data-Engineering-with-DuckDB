CREATE SECRET (    TYPE gcs,    KEY_ID 'your_hmac_access_id',    SECRET 'your_hmac_secret');
COPY orders TO 'gs://my-data-lake/orders/orders.parquet' (FORMAT PARQUET);
