# Flask Lesson 2 - Model App

Forms, Data and a Simple CRUD App with SQLite. A working reference
implementation of everything covered in Lesson 2, matching the code shown on
the slides.

## Setup in PyCharm

1. Open this folder as a PyCharm project (File > Open, select this folder).
2. PyCharm should offer to create a virtual environment automatically. If not:
   File > Settings > Project > Python Interpreter > Add Interpreter > Add Local Interpreter > Virtualenv Environment
3. Open the PyCharm terminal and install Flask:
   ```
   pip install -r requirements.txt
   ```
4. Run `app.py` (right-click it and choose Run, or use the green run arrow).
5. Visit http://127.0.0.1:5000/ in your browser.

`tasks.db` is created automatically the first time the app runs, so there is
nothing to set up beforehand.

## What's inside

- `app.py` - the Flask app: routes, the `get_db()` helper, and the tasks CRUD logic
- `templates/` - Jinja2 templates, using template inheritance from `base.html`
- `static/style.css` - the single stylesheet
- `tasks.db` - created automatically at first run (not included in the repo)

## Routes

| Route | Method | Purpose |
| --- | --- | --- |
| `/feedback` | GET, POST | Feedback form demo: reading form data, Post/Redirect/Get, `flash()` |
| `/tasks` | GET | List all tasks |
| `/tasks/add` | POST | Add a new task (rejects an empty title) |
| `/tasks/complete/<id>` | POST | Mark a task complete |
| `/tasks/delete/<id>` | POST | Delete a task |
| `/tasks/edit/<id>` | GET, POST | Edit an existing task's title (stretch task) |

## Notes for teaching

- Every write (`INSERT`, `UPDATE`, `DELETE`) uses a parameterised `?` query,
  never an f-string.
- Every POST route redirects afterwards (Post/Redirect/Get), so refreshing
  the page never resubmits a form.
- The empty-title validation on `/tasks/add` and `/tasks/edit/<id>` is the
  stretch task from the lesson; delete those checks to show students the
  "before" version if you want them to add it themselves.
