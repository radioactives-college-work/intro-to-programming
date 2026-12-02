import sqlite3

from flask import Flask, flash, redirect, render_template, request, url_for

def get_db():
    conn = sqlite3.connect('details.db')
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS details (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            done INTEGER NOT NULL DEFAULT 0
        )
    ''')
    conn.commit()
    conn.close()

app = Flask(__name__)
app.secret_key = 'change-this-to-something-random'  # required for flash() and sessions

@app.route('/')
def index():
    """Send the home page straight to the task list."""
    return redirect(url_for('sign-in'))



@app.route('/sign-in')
def signin():
    title = request.form.get('title', '').strip()

    if not title:
        flash('Task title cannot be empty.')
        return redirect(url_for('tasks'))

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO tasks (title, done) VALUES (?, 0)',
        (title,)
    )
    conn.commit()
    conn.close()

    flash(f'Added "{title}".')
    return redirect(url_for('tasks'))