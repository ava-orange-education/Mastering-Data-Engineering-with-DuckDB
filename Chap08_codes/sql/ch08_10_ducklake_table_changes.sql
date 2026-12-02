SELECT *
FROM ducklake_table_changes(
    'lake',
    'main',
    'sales',
    2,
    4
);
