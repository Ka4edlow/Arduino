from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

# Ініціалізація бази
def init_db():
    conn = sqlite3.connect('data/energy.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS energy
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  voltage REAL,
                  current REAL,
                  power REAL,
                  temp REAL,
                  humidity REAL)''')
    conn.commit()
    conn.close()

init_db()

# Імітація вставки даних (з Serial Monitor)
def insert_sample_data():
    sample = [
    (220.00, 0.15, 33.00, 24.00, 40.00),
    (220.00, 0.15, 33.00, 24.00, 40.00),
    (220.00, 0.15, 33.00, 24.00, 40.00),
    (220.00, 0.15, 33.00, 24.00, 40.00),
    (220.00, 0.15, 33.00, 24.00, 40.00),
    (220.00, 0.05, 11.00, 24.00, 40.00),
    (220.00, 0.05, 11.00, 24.00, 40.00),
    (220.00, 0.05, 11.00, 24.00, 40.00),
    (220.00, 0.05, 11.00, 24.00, 40.00),
    (220.00, 0.05, 11.00, 24.00, 40.00),
    (220.00, 0.15, 33.00, 24.00, 40.00),
    (220.00, 0.15, 33.00, 24.00, 40.00),
    (220.00, 0.15, 33.00, 24.00, 40.00),
    (220.00, 0.15, 33.00, 24.00, 40.00),
    (220.00, 0.15, 33.00, 24.00, 40.00),
    (220.00, 0.05, 11.00, 24.00, 40.00),
    (220.00, 0.05, 11.00, 24.00, 40.00),
    (220.00, 0.05, 11.00, 24.00, 40.00),
    (220.00, 0.05, 11.00, 24.00, 40.00),
    (220.00, 0.05, 11.00, 24.00, 40.00),
    (220.00, 0.15, 33.00, 24.00, 40.00),
    (220.00, 0.15, 33.00, 24.00, 40.00),
    (220.00, 0.15, 33.00, 24.00, 40.00),
    (220.00, 0.15, 33.00, 24.00, 40.00),
    (220.00, 0.15, 33.00, 24.00, 40.00),
    (220.00, 0.05, 11.00, 24.00, 40.00),
    (220.00, 0.05, 11.00, 24.00, 40.00),
    (220.00, 0.05, 11.00, 24.00, 40.00),
    (220.00, 0.05, 11.00, 24.00, 40.00),
    ]
    conn = sqlite3.connect('data/energy.db')
    c = conn.cursor()
    c.executemany("INSERT INTO energy (voltage, current, power, temp, humidity) VALUES (?,?,?,?,?)", sample)
    conn.commit()
    conn.close()

insert_sample_data()

@app.route('/')
def index():
    conn = sqlite3.connect('data/energy.db')
    c = conn.cursor()
    c.execute("SELECT voltage, current, power, temp, humidity FROM energy")
    rows = c.fetchall()
    conn.close()
    return render_template('index.html', data=rows)

if __name__ == '__main__':
    app.run(debug=True)
