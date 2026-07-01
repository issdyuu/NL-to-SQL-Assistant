import streamlit as st
import sqlite3
from nl_to_sql import get_schema, question_to_sql, is_safe_query, run_query

st.title("Ask your SQLite Database Questions")
st.write("Ask a plain English question about the Chinook music store database.")

conn = sqlite3.connect("Chinook_Sqlite.sqlite")
schema = get_schema(conn)

question = st.text_input("Enter your question here:")

if question:
    with st.spinner("Generating SQL query..."):
        sql = question_to_sql(question, schema)
    st.code(sql, language="sql")
    if is_safe_query(sql):
        results = run_query(conn, sql)
        st.write(results)
    else:
        st.error("Query blocked for safety reasons.")