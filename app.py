from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

# ---------- Database ----------
conn = sqlite3.connect("tasks.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT
)
""")

conn.commit()
conn.close()

# ---------- Get All Tasks ----------
@app.route("/tasks", methods=["GET"])
def get_tasks():
    conn = sqlite3.connect("tasks.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks")

    tasks = [
        {"id": row[0], "title": row[1]}
        for row in cursor.fetchall()
    ]

    conn.close()

    return jsonify(tasks)

# ---------- Add Task ----------
@app.route("/tasks", methods=["POST"])
def add_task():
    data = request.get_json()

    conn = sqlite3.connect("tasks.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO tasks (title) VALUES (?)",
        (data["title"],)
    )

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Task added"
    })

# ---------- Update Task ----------
@app.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    data = request.get_json()

    conn = sqlite3.connect("tasks.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE tasks SET title=? WHERE id=?",
        (data["title"], task_id)
    )

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Task updated"
    })

# ---------- Delete Task ----------
@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    conn = sqlite3.connect("tasks.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM tasks WHERE id=?",
        (task_id,)
    )

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Task deleted"
    })

# ---------- Run ----------
if __name__ == "__main__":
    app.run(debug=True)
