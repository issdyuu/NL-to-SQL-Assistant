# NL-to-SQL Assistant

## Overview
A natural language interface for querying a SQLite database using Claude (Anthropic). 
Type a plain English question and the app translates it into a SQL query, executes it, 
and returns the results.

## How it works
1. The database schema is extracted and passed to Claude as context
2. Claude generates a SQLite-compatible SQL query from the user's question
3. The query is validated for safety before execution
4. Results are returned through a Streamlit web interface

## Tools & Stack
- **Python** — core logic
- **Claude (Anthropic API)** — natural language to SQL translation
- **SQLite / Chinook DB** — sample music store database with customers, invoices, tracks, and artists
- **Streamlit** — interactive web UI
- **python-dotenv** — secure API key management

## Running locally
1. Clone the repo
2. Create a virtual environment: `python -m venv venv && source venv/bin/activate`
3. Install dependencies: `pip install anthropic streamlit python-dotenv`
4. Add your Anthropic API key to a `.env` file: `ANTHROPIC_API_KEY=your_key_here`
5. Run the app: `streamlit run app.py`

## Example questions
- "Which 5 customers have spent the most money total?"
- "How many tracks are in each genre?"
- "Which artist has the most albums?"

## Files
- `nl_to_sql.py` — core logic: schema extraction, Claude API call, safety validation, query execution
- `app.py` — Streamlit UI
- `explore.py` — schema exploration script used during development
