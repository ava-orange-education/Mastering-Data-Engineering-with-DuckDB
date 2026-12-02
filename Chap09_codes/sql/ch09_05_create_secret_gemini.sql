CREATE SECRET gemini_key (
TYPE HTTP,
BEARER_TOKEN 'your-gemini-api-key');
-- Or
CREATE SECRET gemini_key (
    TYPE LLM,
    PROVIDER GEMINI,
    API_KEY 'your-gemini-api-key');
-- Confirm the secret was registered with the expected type and provider
SELECT name, type, provider FROM duckdb_secrets();
