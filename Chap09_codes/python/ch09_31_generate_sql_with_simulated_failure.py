def generate_sql(question, schema, error_context=None):
    """Ask the language model to generate SQL."""
    system_prompt = (
        "You are a SQL expert. Generate a DuckDB SQL query to answer "
        "the user's question. Return ONLY the SQL query, no explanation. "
        "Use only SELECT statements. "
        f"Database schema:\n{schema}"
    )

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": question}
    ]

    if error_context:
        messages.append({
            "role": "user",
            "content": f"The previous query failed with: {error_context}. "
                       f"Please fix the query."
        })

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=0
    )

    sql = response.choices[0].message.content.strip()
    sql = sql.replace("```sql", "").replace("```", "").strip()

    # Simulate a first-attempt failure for demonstration
    if error_context is None and "growth" in question.lower():
        sql = sql.replace("sale_date", "sales_date") 
    return sql
