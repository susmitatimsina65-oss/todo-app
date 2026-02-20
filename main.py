import json
import os

TODO_FILE = "todos.json"

def load():
    if os.path.exists(TODO_FILE):
        with open(TODO_FILE) as f:
            return json.load(f)
    return []

def save(todos):
    with open(TODO_FILE, "w") as f:
        json.dump(todos, f)

def add(task):
    todos = load()
    todos.append({"task": task, "done": False, "created_at": ""})
    save(todos)
    print(f"Added: {task}")

def list_todos():
    for i, t in enumerate(load()):
        status = "✓" if t["done"] else "○"
        print(f"{i+1}. [{status}] {t['task']}")

def done(idx):
    todos = load()
    todos[idx-1]["done"] = True
    save(todos)

if __name__ == "__main__":
    import sys
    cmd = sys.argv[1] if len(sys.argv) > 1 else "list"
    if cmd == "add":
        add(" ".join(sys.argv[2:]))
    elif cmd == "done":
        done(int(sys.argv[2]))
    else:
        list_todos()

def remove(idx):
    todos = load()
    removed = todos.pop(idx-1)
    save(todos)
    print(f"Removed: {removed['task']}")
