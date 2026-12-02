"""
Flask Lesson 2 - Model App
Forms, Data and a Simple CRUD App with SQLite

Demonstrates, in order:
- Reading form data with request.form
- The Post/Redirect/Get pattern with flash() messages
- A SQLite-backed Task List with full CRUD (Create, Read, Update, Delete)
- Parameterised queries throughout (never build SQL with an f-string)

Run with: python app.py
Then visit http://127.0.0.1:5000/
"""

import sqlite3

from flask import Flask, flash, redirect, render_template, request, url_for

app = Flask(__name__)
app.secret_key = 'change-this-to-something-random'  # required for flash() and sessions


def get_db():
    """Open a fresh SQLite connection for this request.

    row_factory = sqlite3.Row lets query results be read by column name,
    e.g. row['title'], instead of only by position.
    """
    conn = sqlite3.connect('tasks.db')
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Create the tasks table if it doesn't already exist. Called once at startup."""
    conn = get_db()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            done INTEGER NOT NULL DEFAULT 0
        )
    ''')
    conn.commit()
    conn.close()


@app.route('/')
def index():
    """Send the home page straight to the task list."""
    return redirect(url_for('tasks'))


# ---------------------------------------------------------------------------
# Feedback form demo: GET/POST, Post/Redirect/Get, and flash()
# ---------------------------------------------------------------------------

@app.route('/feedback', methods=['GET', 'POST'])
def feedback():
    """Show a feedback form (GET) and handle its submission (POST).

    POST reads the message, flashes a confirmation, then redirects back to
    this same route as a GET. Refreshing the page after submitting reloads
    the GET view rather than resubmitting the form.
    """
    if request.method == 'POST':
        message = request.form['message']
        print(f'Received: {message}')
        flash('Thanks, your feedback was received.')
        return redirect(url_for('feedback'))
    return render_template('feedback.html')


# ---------------------------------------------------------------------------
# Task List CRUD app
# ---------------------------------------------------------------------------

@app.route('/tasks')
def tasks():
    """Read every row from the tasks table and list them."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM tasks ORDER BY id')
    rows = cursor.fetchall()
    conn.close()
    return render_template('tasks.html', tasks=rows)


@app.route('/tasks/add', methods=['POST'])
def add_task():
    """Insert a new task from the submitted form, then redirect back."""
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


@app.route('/tasks/complete/<int:task_id>', methods=['POST'])
def complete_task(task_id):
    """Mark a single task as done, then redirect back."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('UPDATE tasks SET done = 1 WHERE id = ?', (task_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('tasks'))


@app.route('/tasks/delete/<int:task_id>', methods=['POST'])
def delete_task(task_id):
    """Delete a single task, then redirect back."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('tasks'))


# ---------------------------------------------------------------------------
# Stretch task: editing an existing row instead of only inserting/deleting
# ---------------------------------------------------------------------------

@app.route('/tasks/edit/<int:task_id>', methods=['GET', 'POST'])
def edit_task(task_id):
    """Show a form pre-filled with the task's title (GET) and save changes (POST)."""
    conn = get_db()
    cursor = conn.cursor()

    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        if not title:
            flash('Task title cannot be empty.')
            conn.close()
            return redirect(url_for('edit_task', task_id=task_id))

        cursor.execute('UPDATE tasks SET title = ? WHERE id = ?', (title, task_id))
        conn.commit()
        conn.close()
        flash('Task updated.')
        return redirect(url_for('tasks'))

    cursor.execute('SELECT * FROM tasks WHERE id = ?', (task_id,))
    task = cursor.fetchone()
    conn.close()
    return render_template('edit_task.html', task=task)


if __name__ == '__main__':
    init_db()
    app.run(debug=True)
