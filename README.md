# Expense Tracker (Flask + SQLite)

## Description
A minimal expense tracker web app with a Flask backend (SQLite) and a simple frontend (HTML/JS).

## Run locally
1. Create a virtual environment (recommended):
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
2. Run the app:
   ```bash
   python app.py
   ```
3. Open your browser at `http://127.0.0.1:5000/`

## Features
- Add expense (title, amount, category, date)
- List expenses
- Delete expense
- View total expenses

## Notes
- Database file `expenses.db` will be created next to `app.py` automatically.
