CREATE TABLE research_passages (
    idx INT,
    content VARCHAR
);

INSERT INTO research_passages VALUES
    (1, 'Hash join algorithms partition both inputs using a hash function on the join key'),
    (2, 'Nested loop joins iterate over each pair of tuples from two relations'),
    (3, 'Sort-merge join first sorts both inputs on the join key then merges them'),
    (4, 'Columnar storage formats improve analytical query performance'),
    (5, 'Cyclic join queries involve three or more relations forming a cycle in the join graph'),
    (6, 'Index nested loop joins use an index on the inner relation to speed up lookups'),
    (7, 'Query optimizers use cost models to select the best join order'),
    (8, 'Vectorized execution processes data in batches rather than tuple at a time');
