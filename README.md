# Multi-Tool Medical Agent (DB + Web)

This project routes medical questions to either:
- SQLite database tools for statistics/data questions, or
- a Tavily-backed web search tool for general medical knowledge.

## Prerequisites
- Python 3.10+
- API keys:
  - `GITHUB_TOKEN` for GitHub Models (OpenAI-compatible)
  - `TAVILY_API_KEY` for Tavily web search

## Setup
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file in the project root (or export env vars in your shell):
```bash
GITHUB_TOKEN=your_github_models_token
TAVILY_API_KEY=your_tavily_api_key
```

## Run (Notebook)
Open the notebook and run the cells in order:
- `tools_notebook.ipynb`

The notebook builds the main agent and exposes an async `ask()` function.

## Example Questions
- Data/statistics: "What is the average age of patients with heart disease (target=1)?"
- General knowledge: "What is hypertension?"

## Optional: Rebuild Databases
SQLite databases are already present under `DBs/`. If you want to regenerate them:
1) Update `csv_to_sqlite.py` to read CSVs from `CSVs/` and write to `DBs/`.
2) Run:
```bash
python csv_to_sqlite.py
```

Note: The current script expects CSVs in the project root and writes DBs to the root.
If you keep the CSVs in `CSVs/` and DBs in `DBs/`, adjust the paths accordingly.
