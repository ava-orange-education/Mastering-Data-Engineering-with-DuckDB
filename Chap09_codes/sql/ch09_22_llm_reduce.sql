SELECT llm_reduce(
    {'model_name': 'summarizer'},
    {'prompt': 'Summarize the following customer feedback into key themes', 'context_columns': [{'data': comment}]}
) AS themes
FROM feedback;
