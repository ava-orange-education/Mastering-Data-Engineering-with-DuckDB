CREATE TABLE feedback AS
SELECT * FROM (
  VALUES
  ('The app is fast and intuitive'),
  ('The interface is confusing and slow'),
  ('Great performance but lacks features')
) AS t(comment);

SELECT
   comment,
   llm_complete(
       {'model_name': 'summarizer'},
       {'prompt_name': 'summarize_text', 'context_columns': [{'data': comment}]}
   ) AS summary
FROM feedback;
