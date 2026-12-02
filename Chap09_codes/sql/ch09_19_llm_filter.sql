SELECT *
FROM feedback
WHERE llm_filter(
    {'model_name': 'summarizer'},
    {'prompt': 'Is this comment about performance issues?', 'context_columns': [{'data': comment}]}
);
