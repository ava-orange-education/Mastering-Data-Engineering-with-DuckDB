ATTACH 'warehouse' AS my_catalog (
    TYPE ICEBERG,
    SECRET iceberg_secret,
    ENDPOINT 'https://catalog.example.com'
);
