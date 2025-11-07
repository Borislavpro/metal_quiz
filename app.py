from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__)

# --- Създаване на база данни ---
def init_db():
    conn = sqlite3.connect('results.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            score INTEGER,
            total INTEGER,
            date TEXT
        )
    ''')
    conn.commit()
    conn.close()

init_db()

# --- Главна страница ---
@app.route('/')
def home():
    return render_template('index.html')

# --- Получаване на резултат от викторината ---
@app.route('/submit', methods=['POST'])
def submit():
    data = request.get_json()
    name = data.get('name')
    score = data.get('score')
    total = data.get('total')
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    conn = sqlite3.connect('results.db')
    c = conn.cursor()
    c.execute("INSERT INTO results (name, score, total, date) VALUES (?, ?, ?, ?)", (name, score, total, date))
    conn.commit()
    conn.close()

    return jsonify({"message": "Резултатът е записан успешно!"})

# --- Преглед на всички резултати (по избор) ---
@app.route('/results')
def show_results():
    conn = sqlite3.connect('results.db')
    c = conn.cursor()
    c.execute("SELECT name, score, total, date FROM results ORDER BY date DESC")
    data = c.fetchall()
    conn.close()
    html = "<h2>📊 Резултати от теста</h2><table border='1' cellpadding='5'><tr><th>Име</th><th>Резултат</th><th>Дата</th></tr>"
    for row in data:
        html += f"<tr><td>{row[0]}</td><td>{row[1]}/{row[2]}</td><td>{row[3]}</td></tr>"
    html += "</table>"
    return html

if __name__ == '__main__':
    app.run(debug=True, port=5000) # <-- Тук е направена промяната!