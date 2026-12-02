BEGIN;
INSERT INTO lake.sales VALUES (4, 104, '2025-01-04', 300.00);
CALL lake.set_commit_message('User_1', 'Adding January order');
COMMIT;
