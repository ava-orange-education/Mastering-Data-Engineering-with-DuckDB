-- Install and Load llm Extension
-- The llm extension depends on the http_request community extension,
-- which must be available for your DuckDB version and platform.
INSTALL llm FROM community;
LOAD llm;
-- Confirm that the extension is available
SELECT * FROM duckdb_extensions() WHERE extension_name = 'llm';
