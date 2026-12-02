# mybianalyzer.py
import duckdb
from openai import OpenAI

client = OpenAI(api_key="your-openai-api-key")
MODEL = "gpt-4o-mini"
MAX_RETRIES = 3


def get_schema(con):
    """Extract the database schema as a string."""
    tables = con.execute(
        "SELECT table_name FROM information_schema.tables "
        "WHERE table_schema = 'main'"
    ).fetchall()

    schema_parts = []
    for (table_name,) in tables:
        columns = con.execute(
            "SELECT column_name, data_type "
            "FROM information_schema.columns "
            "WHERE table_name = ? AND table_schema = 'main'",
            [table_name]
        ).fetchall()

        cols = ", ".join(f"{name} {dtype}" for name, dtype in columns)
        schema_parts.append(f"{table_name}({cols})")

    return "\n".join(schema_parts)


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
    # Remove markdown code fences if present
    sql = sql.replace("```sql", "").replace("```", "").strip()
    return sql


def format_answer(question, sql, results, columns):
    """Generate a natural language answer from the results."""
    result_text = f"Columns: {columns}\nData: {results[:20]}"

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system",
             "content": "You are a helpful data analyst. Given a question, "
                        "the SQL that was run, and the results, provide a "
                        "clear natural language answer."},
            {"role": "user",
             "content": f"Question: {question}\n"
                        f"SQL: {sql}\n"
                        f"Results: {result_text}"}
        ],
        temperature=0
    )

    return response.choices[0].message.content.strip()


def ask(question, db_path="sales.duckdb"):
    """Main entry point: ask a question, get an answer."""
    con = duckdb.connect(db_path, read_only=True)
    schema = get_schema(con)

    print(f"\nQuestion: {question}")
    print("-" * 60)

    sql = None
    error_context = None

    for attempt in range(MAX_RETRIES):
        sql = generate_sql(question, schema, error_context)
        print(f"Generated SQL (attempt {attempt + 1}):\n{sql}\n")

        try:
            result = con.execute(sql)
            columns = [desc[0] for desc in result.description]
            rows = result.fetchall()

            print(f"Results: {len(rows)} rows returned")
            for row in rows[:10]:
                print(f"  {row}")

            answer = format_answer(question, sql, rows, columns)
            print(f"\nAnswer: {answer}")
            con.close()
            return answer

        except Exception as e:
            error_context = str(e)
            print(f"Error on attempt {attempt + 1}: {error_context}")

    print("Failed to generate a valid query after all retries.")
    con.close()
    return None


if __name__ == "__main__":
    ask("What is the total revenue by product category?")
    ask("Which region had the highest sales in March 2024?")
