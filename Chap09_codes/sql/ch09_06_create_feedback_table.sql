CREATE TABLE feedback AS
SELECT * FROM (
    VALUES
    ('The app is fast and intuitive'),
    ('The interface is confusing and slow'),
    ('Great performance but lacks features')
) AS t(comment);
