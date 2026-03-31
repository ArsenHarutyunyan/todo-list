import pytest
import os
from main import Todo, TodoList

@pytest.fixture(autouse=True)
def cleanup():
    yield
    if os.path.exists("todos.json"):
        os.remove("todos.json")

def test_todo_creation():
    t = Todo("Buy milk")
    assert t.title == "Buy milk"
    assert t.done is False

def test_todo_complete():
    t = Todo("Study Python")
    t.complete()
    assert t.done is True

def test_todo_list_add():
    tl = TodoList()
    tl.add("Test task")
    assert len(tl.todos) == 1

def test_todo_list_complete():
    tl = TodoList()
    tl.add("Task 1")
    tl.complete(0)
    assert tl.todos[0].done is True

def test_todo_list_delete():
    tl = TodoList()
    tl.add("Delete me")
    tl.delete(0)
    assert len(tl.todos) == 0

def test_todo_list_pending():
    tl = TodoList()
    tl.add("A"); tl.add("B"); tl.add("C")
    tl.complete(0)
    assert len(tl.pending()) == 2
