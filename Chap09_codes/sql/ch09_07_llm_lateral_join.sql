SELECT
    f.comment,
    r.response AS analysis
FROM feedback f,
LATERAL (
    SELECT * FROM llm(
        f.comment,
        provider := 'gemini',
        model := 'gemini-2.5-flash'
    )
) r;
