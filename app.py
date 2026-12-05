
from flask import Flask, request, redirect, session, render_template_string
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "lab5-secret-key"

users = {}
tasks = {}
task_id = 1

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>PyTodo Pro</title>
</head>
<body>
    <h1>PyTodo Pro</h1>
    {{ content|safe }}
</body>
</html>
"""

def page(content):
    return render_template_string(HTML, content=content)

@app.route("/")
def home():
    if "username" not in session:
        return redirect("/login")

    username = session["username"]
    rows = ""

    for task in tasks.get(username, []):
        status = "done" if task["completed"] else ""
        rows += f"""
        <tr class="{status}">
            <td class="title-cell">{task['title']}</td>
            <td>
                <form method="POST" action="/tasks/{task['id']}/complete">
                    <button class="check-btn">Complete</button>
                </form>
            </td>
        </tr>
        """

    return page(f"""
        <p>Welcome, {username}!</p>
        <a href="/tasks/new">+ New Task</a>
        <a href="/logout">Log out</a>
        <h2>My Tasks</h2>
        <table>{rows}</table>
    """)

@app.route("/register", methods=["GET", "POST"])
def register():
    error = ""

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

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
            return redirect("/login")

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
        username = request.form["username"]
        password = request.form["password"]

        if username in users and check_password_hash(users[username], password):
            session["username"] = username
            return redirect("/")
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
    global task_id

    if "username" not in session:
        return redirect("/login")

    if request.method == "POST":
        username = session["username"]
        tasks[username].append({
            "id": task_id,
            "title": request.form["title"],
            "completed": False
        })
        task_id += 1
        return redirect("/")

    return page("""
        <h2>New Task</h2>
        <form method="POST">
            <input name="title" placeholder="Task title" required>
            <button type="submit">Create Task</button>
        </form>
    """)

@app.route("/tasks/<int:task_id>/complete", methods=["POST"])
def complete_task(task_id):
    if "username" not in session:
        return redirect("/login")

    for task in tasks.get(session["username"], []):
        if task["id"] == task_id:
            task["completed"] = True

    return redirect("/")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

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
    app.run(host="0.0.0.0", port=5000)
