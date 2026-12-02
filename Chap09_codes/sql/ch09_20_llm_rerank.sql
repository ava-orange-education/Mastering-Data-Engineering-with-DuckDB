SELECT llm_rerank(
    {'model_name': 'summarizer'},
    {'prompt': 'user experience feedback', 'context_columns': [{'data': comment}]}
)
FROM feedback;
