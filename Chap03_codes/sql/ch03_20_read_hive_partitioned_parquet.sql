SELECT *
FROM read_parquet('data/year=*/month=*/day=*/*.parquet')
WHERE year = '2024' AND month = '03';
