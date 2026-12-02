SELECT *
FROM llm(
 'Explain DuckDB',
 provider := 'gemini',
 model := 'gemini-2.5-flash');
