"""
Project 2: Todo List with File Storage
Topics: OOP, file I/O, error handling
Day 2-3
"""
import json
import os
from datetime import datetime

SAVE_FILE = "todos.json"


class Todo:
    def __init__(self, title: str, done: bool = False, created_at: str = None):
        self.title = title
        self.done = done
        self.created_at = created_at or datetime.now().strftime("%Y-%m-%d %H:%M")

    def complete(self):
        self.done = True

    def to_dict(self) -> dict:
        return {"title": self.title, "done": self.done, "created_at": self.created_at}

    @classmethod
    def from_dict(cls, data: dict) -> "Todo":
        return cls(**data)

    def __str__(self) -> str:
        status = "✅" if self.done else "⬜"
        return f"{status} {self.title}  ({self.created_at})"


class TodoList:
    def __init__(self):
        self.todos: list[Todo] = []
        self.load()

    def add(self, title: str) -> Todo:
        todo = Todo(title)
        self.todos.append(todo)
        self.save()
        return todo

    def complete(self, index: int) -> Todo:
        if not (0 <= index < len(self.todos)):
            raise IndexError(f"No todo at position {index + 1}")
        self.todos[index].complete()
        self.save()
        return self.todos[index]

    def delete(self, index: int) -> Todo:
        if not (0 <= index < len(self.todos)):
            raise IndexError(f"No todo at position {index + 1}")
        todo = self.todos.pop(index)
        self.save()
        return todo

    def pending(self) -> list[Todo]:
        return [t for t in self.todos if not t.done]

    def save(self):
        with open(SAVE_FILE, "w") as f:
            json.dump([t.to_dict() for t in self.todos], f, indent=2)

    def load(self):
        if os.path.exists(SAVE_FILE):
            try:
                with open(SAVE_FILE) as f:
                    data = json.load(f)
                self.todos = [Todo.from_dict(d) for d in data]
            except (json.JSONDecodeError, KeyError):
                print("⚠️  Could not load saved todos, starting fresh.")
                self.todos = []

    def show(self):
        if not self.todos:
            print("  No todos yet!")
            return
        for i, todo in enumerate(self.todos, 1):
            print(f"  {i}. {todo}")


def main():
    todo_list = TodoList()
    print("📝 Todo List  (commands: add / done / delete / list / quit)")
    print("-" * 50)

    while True:
        try:
            cmd = input(">>> ").strip().lower()
            if cmd in ("quit", "q", "exit"):
                break
            elif cmd == "list":
                todo_list.show()
            elif cmd.startswith("add "):
                title = cmd[4:].strip()
                todo = todo_list.add(title)
                print(f"  ➕ Added: {todo.title}")
            elif cmd.startswith("done "):
                idx = int(cmd[5:].strip()) - 1
                todo = todo_list.complete(idx)
                print(f"  ✅ Completed: {todo.title}")
            elif cmd.startswith("delete "):
                idx = int(cmd[7:].strip()) - 1
                todo = todo_list.delete(idx)
                print(f"  🗑️  Deleted: {todo.title}")
            else:
                print("  Commands: add <text> | done <num> | delete <num> | list | quit")
        except (ValueError, IndexError) as e:
            print(f"  ❌ {e}")
        except KeyboardInterrupt:
            break

    print(f"\n  📌 {len(todo_list.pending())} tasks remaining. Bye!")


if __name__ == "__main__":
    main()

# ─── TODO ────────────────────────────────────
# 1. Add priority levels (high / medium / low)
# 2. Add due dates
# 3. Add filter command: pending / completed
# 4. Sort by priority or date
