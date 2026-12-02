SELECT *
FROM llm(
'Explain DuckDB',
provider := 'gemini',
model := 'gemini-2.5-flash',
api_key := 'your-gemini-api-key');
