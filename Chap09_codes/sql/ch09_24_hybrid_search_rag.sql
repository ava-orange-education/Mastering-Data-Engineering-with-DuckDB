WITH query_embedding AS (
    SELECT llm_embedding(
        {'model_name': 'text-embedding-3-small'},
        {'context_columns': [{'data': 'join algorithms in databases'}]}
    )::DOUBLE[1536] AS embedding
),

vector_search AS (
    SELECT
        idx,
        content,
        array_cosine_similarity(
            query_embedding.embedding,
            llm_embedding(
                {'model_name': 'text-embedding-3-small'},
                {'context_columns': [{'data': content}]}
            )::DOUBLE[1536]
        ) AS score
    FROM research_passages, query_embedding
    ORDER BY score DESC
    LIMIT 5
),

top_candidates AS (
    SELECT content
    FROM vector_search
    ORDER BY score DESC
    LIMIT 5
)

SELECT llm_rerank(
    {'model_name': 'summarizer'},
    {'prompt': 'passages about cyclic joins', 'context_columns': [{'data': content}]}
)
FROM top_candidates;
