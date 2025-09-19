from flask import Flask, g, jsonify, request, send_from_directory, render_template
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / 'expenses.db'

def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(str(DB_PATH))
        db.row_factory = sqlite3.Row
    return db

def init_db():
    db = get_db()
    db.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT,
            date TEXT NOT NULL
        )
    ''')
    db.commit()

app = Flask(__name__, static_folder='static', template_folder='templates')

# ✅ Initialize DB once when app starts
with app.app_context():
    init_db()

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/expenses', methods=['GET', 'POST'])
def expenses():
    db = get_db()
    if request.method == 'GET':
        cur = db.execute('SELECT * FROM expenses ORDER BY date DESC, id DESC')
        rows = [dict(r) for r in cur.fetchall()]
        return jsonify(rows)
    else:
        data = request.get_json()
        title = data.get('title','').strip()
        try:
            amount = float(data.get('amount',0))
        except:
            return jsonify({'error':'Invalid amount'}), 400
        category = data.get('category','').strip()
        date = data.get('date','').strip()
        if not title or amount <= 0 or not date:
            return jsonify({'error':'Missing required fields'}), 400
        cur = db.execute('INSERT INTO expenses (title, amount, category, date) VALUES (?,?,?,?)',
                         (title, amount, category, date))
        db.commit()
        new_id = cur.lastrowid
        cur = db.execute('SELECT * FROM expenses WHERE id=?', (new_id,))
        row = dict(cur.fetchone())
        return jsonify(row), 201

@app.route('/api/expenses/<int:expense_id>', methods=['DELETE'])
def delete_expense(expense_id):
    db = get_db()
    cur = db.execute('DELETE FROM expenses WHERE id=?', (expense_id,))
    db.commit()
    if cur.rowcount:
        return jsonify({'status':'deleted'})
    return jsonify({'error':'not found'}), 404

@app.route('/api/total', methods=['GET'])
def total():
    db = get_db()
    cur = db.execute('SELECT SUM(amount) as total FROM expenses')
    row = cur.fetchone()
    total = row['total'] if row['total'] is not None else 0.0
    return jsonify({'total': total})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
