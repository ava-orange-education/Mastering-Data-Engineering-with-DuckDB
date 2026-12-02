SELECT
    comment,
    llm_embedding(
        {'model_name': 'text-embedding-3-small'},
        {'context_columns': [{'data': comment}]}
    ) AS embedding
FROM feedback;
