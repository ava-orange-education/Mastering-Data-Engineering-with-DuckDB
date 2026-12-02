COPY (SELECT * FROM 'data.csv') TO 'data_converted.parquet' (FORMAT PARQUET, COMPRESSION 'UNCOMPRESSED');
