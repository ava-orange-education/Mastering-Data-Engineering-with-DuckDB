SELECT * FROM read_csv(
  'orders.csv',
  auto_type_candidates = ['VARCHAR']
);
