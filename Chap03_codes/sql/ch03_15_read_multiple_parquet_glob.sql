SELECT * FROM 'test/*.parquet';
SELECT *, filename FROM read_parquet('test/*.parquet');
