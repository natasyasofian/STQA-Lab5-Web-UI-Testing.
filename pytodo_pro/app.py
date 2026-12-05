
from flask import Flask, request, redirect, url_for, session, render_template_string
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "lab5-testing-secret-key"

users = {}
tasks = {}
next_task_id = 1

STYLE = """
<style>
body { font-family: Arial; margin: 40px; background: #f4f5f7; }
.container { max-width: 850px; margin: auto; background: white;
padding: 30px; border-radius: 10px; }
input, select { padding: 10px; margin: 8px 0; width: 95%; }
button { padding: 10px 16px; background: #23456b;
color: white; border: none; cursor: pointer; }
a { color: #23456b; margin-right: 12px; }
.error { color: red; }
.done { background: #e0f0e0; text-decoration: line-through; }
table { width: 100%; border-collapse: collapse; }
td, th { padding: 12px; border-bottom: 1px solid #ddd; }
</style>
"""

def page(content):
    return render_template_string(
        STYLE + '<div class="container"><h1>PyTodo Pro</h1>'
        + content + '</div>'
    )

@app.route("/")
def home():
    if "username" not in session:
        return redirect(url_for("login"))

    username = session["username"]
    user_tasks = tasks.get(username, [])

    rows = ""
    for task in user_tasks:
        status = "done" if task["completed"] else ""
        rows += f"""
        <tr class="{status}">
          <td class="title-cell">{task['title']}</td>
          <td>{task['category']}</td>
          <td>{task['due_date']}</td>
          <td>{task['urgency']}</td>
          <td>
            <form method="POST" action="/tasks/{task['id']}/complete">
              <button class="check-btn" type="submit">✓</button>
            </form>
          </td>
        </tr>
        """

    return page(f"""
    <p>Welcome, {username}!</p>
    <a href="/tasks/new">+ New Task</a>
    <a href="/logout">Log out</a>
    <h2>My Tasks</h2>
    <table>
      <tr><th>Title</th><th>Category</th><th>Due Date</th>
      <th>Urgency</th><th>Complete</th></tr>
      {rows}
    </table>
    """)

@app.route("/register", methods=["GET", "POST"])
def register():
    error = ""

    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        if not 3 <= len(username) <= 20 or not all(
            c.isalnum() or c == "_" for c in username
        ):
            error = "Invalid username"
        elif len(password) < 9:
            error = "Password must be at least 9 characters"
        elif username in users:
            error = "Username already exists"
        else:
            users[username] = generate_password_hash(password)
            tasks[username] = []
            return redirect(url_for("login"))

    return page(f"""
    <h2>Register</h2>
    <p class="error">{error}</p>
    <form method="POST">
      <input name="username" placeholder="Username" required>
      <input name="password" type="password" placeholder="Password" required>
      <button type="submit">Register</button>
    </form>
    <a href="/login">Log in</a>
    """)

@app.route("/login", methods=["GET", "POST"])
def login():
    error = ""

    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        if username in users and check_password_hash(
            users[username], password
        ):
            session["username"] = username
            return redirect(url_for("home"))

        error = "Invalid username or password"

    return page(f"""
    <h2>Log in</h2>
    <p class="error">{error}</p>
    <form method="POST">
      <input name="username" placeholder="Username" required>
      <input name="password" type="password" placeholder="Password" required>
      <button type="submit">Log in</button>
    </form>
    <a href="/register">Register</a>
    """)

@app.route("/tasks/new", methods=["GET", "POST"])
def new_task():
    global next_task_id

    if "username" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        username = session["username"]

        task = {
            "id": next_task_id,
            "title": request.form.get("title", ""),
            "category": request.form.get("category", "General"),
            "due_date": request.form.get("due_date", ""),
            "urgency": request.form.get("urgency", "Normal"),
            "completed": False
        }

        next_task_id += 1
        tasks[username].append(task)
        return redirect(url_for("home"))

    return page("""
    <h2>New Task</h2>
    <form method="POST">
      <input name="title" placeholder="Task title" required>
      <input name="category" placeholder="Category">
      <input name="due_date" type="date">
      <select name="urgency">
        <option>Normal</option>
        <option>High</option>
        <option>Low</option>
      </select>
      <button type="submit">Create Task</button>
    </form>
    """)

@app.route("/tasks/<int:task_id>/complete", methods=["POST"])
def complete_task(task_id):
    if "username" not in session:
        return redirect(url_for("login"))

    for task in tasks.get(session["username"], []):
        if task["id"] == task_id:
            task["completed"] = True
            break

    return redirect(url_for("home"))

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

@app.route("/api/register", methods=["POST"])
def api_register():
    data = request.get_json() or {}
    username = data.get("username", "")
    password = data.get("password", "")

    if not 3 <= len(username) <= 20 or not all(
        c.isalnum() or c == "_" for c in username
    ):
        return {"error": "Invalid username"}, 400

    if len(password) < 9:
        return {"error": "Password too short"}, 400

    if username in users:
        return {"error": "Username exists"}, 400

    users[username] = generate_password_hash(password)
    tasks[username] = []

    return {"message": "Registration successful"}, 201

if __name__ == "__main__":
    app.run(debug=True)
