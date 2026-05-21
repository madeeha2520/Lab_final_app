from flask import Flask, request, render_template, redirect, url_for
import sqlite3

app = Flask(__name__)
DATABASE = '/app/data/database.db'

def init_db():
    with sqlite3.connect(DATABASE) as conn:
        conn.execute('''CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL
        )''')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/users')
def list_users():
    with sqlite3.connect(DATABASE) as conn:
        users = conn.execute('SELECT * FROM users').fetchall()
    return render_template('users.html', users=users)

@app.route('/add_user', methods=['POST'])
def add_user():
    name = request.form['name']
    email = request.form['email']
    with sqlite3.connect(DATABASE) as conn:
        conn.execute('INSERT INTO users (name, email) VALUES (?, ?)', (name, email))
    return redirect(url_for('list_users'))

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000, debug=False)
