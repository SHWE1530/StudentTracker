
from flask import Flask, request, redirect

app = Flask(__name__)

tasks = []


# Home page - Add and View Tasks
@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        task = request.form.get("task", "").strip()

        if task:
            tasks.append({
                "name": task,
                "completed": False
            })

        return redirect("/")

    items = ""

    for index, task in enumerate(tasks):

        status = "Completed" if task["completed"] else "Pending"

        items += f"""
        <li>
            {task["name"]} - {status}

            <form method="POST" action="/complete/{index}">
                <button type="submit">Mark Completed</button>
            </form>

            <form method="POST" action="/delete/{index}">
                <button type="submit">Delete Task</button>
            </form>
        </li>
        """

    return f"""
    <html>
    <head>
        <title>Student Task Tracker</title>
    </head>

    <body style="font-family:Arial; margin:40px">

        <h1>Student Task Tracker</h1>

        <form method="POST">
            <input name="task"
                   placeholder="Enter a task"
                   required>

            <button type="submit">Add Task</button>
        </form>

        <h2>My Tasks</h2>

        <ul>
            {items}
        </ul>

    </body>
    </html>
    """


# Mark Task as Completed
@app.route("/complete/<int:index>", methods=["POST"])
def complete_task(index):

    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True

    return redirect("/")


# Delete Task
@app.route("/delete/<int:index>", methods=["POST"])
def delete_task(index):

    if 0 <= index < len(tasks):
        tasks.pop(index)

    return redirect("/")


# Run Application
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
