import sqlite3
import os
from dotenv import load_dotenv
import anthropic

load_dotenv()
client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

def get_schema(conn):
    cursor = conn.cursor()
    cursor.execute("SELECT sql FROM sqlite_master WHERE type='table'")
    return "\n".join(row[0] for row in cursor.fetchall())

def question_to_sql(question, schema):
    prompt = f"""Given this SQLite database schema:
{schema}

Write a SQLite query to answer this question: {question}

Important: Use SQLite syntax only. Use LIMIT instead of TOP. 
Return ONLY the SQL query, no explanation, no markdown formatting."""

    response = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=150,
        messages=[{"role": "user", "content": prompt}]
    )
    return response.content[0].text.strip()

def is_safe_query(sql):
    forbidden = ["DROP", "DELETE", "UPDATE", "INSERT", "ALTER", "TRUNCATE"]
    return not any(word in sql.upper() for word in forbidden)

def run_query(conn, sql):
    cursor = conn.cursor()
    cursor.execute(sql)
    return cursor.fetchall()

if __name__ == "__main__":
    conn = sqlite3.connect("Chinook_Sqlite.sqlite")
    schema = get_schema(conn)
    print("Schema loaded, sending request to Claude...")

    question = "Which 5 customers have spent the most money total?"
    sql = question_to_sql(question, schema)
    print("Generated SQL:\n", sql)

    if is_safe_query(sql):
        results = run_query(conn, sql)
        print("Query Results:\n", results)
    else:
        print("Query blocked for safety reasons.")

    conn.close()