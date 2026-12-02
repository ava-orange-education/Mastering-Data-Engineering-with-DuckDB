SELECT *
FROM read_json(
  'data.json',
  columns = {
    col1: 'INTEGER',
    col2: 'BOOLEAN',
    col3: 'VARCHAR'
  });
