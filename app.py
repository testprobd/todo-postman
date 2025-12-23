from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)

# -------------------------------
# File setup (SAFE & RELIABLE)
# -------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(BASE_DIR, "todo.json")

# Create file if it does not exist
if not os.path.exists(file_path):
    with open(file_path, "w") as f:
        json.dump([], f)
    print("✅ todo.json created at:", file_path)
else:
    print("ℹ️ todo.json already exists at:", file_path)

# -------------------------------
# GET all todos
# -------------------------------
@app.route("/todos", methods=["GET"])
def get_todos():
    with open(file_path, "r") as f:
        todos = json.load(f)
    return jsonify(todos)

# -------------------------------
# ADD a new todo
# -------------------------------
@app.route("/todos", methods=["POST"])
def add_todo():
    data = request.get_json()

    # Validate input
    if not data or "todo" not in data:
        return jsonify({"error": "No todo provided"}), 400

    new_task = data["todo"]

    # Read existing todos
    with open(file_path, "r") as f:
        todos = json.load(f)

    # Generate auto-increment ID
    if todos:
        new_id = todos[-1]["id"] + 1
    else:
        new_id = 1

    # Add new todo
    todos.append({
        "id": new_id,
        "task": new_task
    })

    # Save back to file
    with open(file_path, "w") as f:
        json.dump(todos, f, indent=4)

    return jsonify({
        "message": "Todo added successfully!",
        "todo": {"id": new_id, "task": new_task}
    }), 201

# -------------------------------
# Run the app
# -------------------------------
if __name__ == "__main__":
    app.run(debug=True)
