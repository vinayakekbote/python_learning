from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Todos(BaseModel) :
    id :int
    name :str
    completed :bool

todos = []

@app.post("/todos")
def createTodos(todo :Todos) :
    todos.append(todo)
    return {
        "message" : "todos created successfully",
        "data" : todo
    }

@app.get("/todos")
def getTodos() :
    return {
        "message" : "get todos successfully",
        "data" : todos
    }

@app.get("/todos/{id}")
def getById(id :int) :
    for tod in todos :
        if id == tod.id :
            return tod
    return {
        "error" : "totos not found"
    }

@app.put("/todos/{id}")
def updateTodos(id :int, updated_todo: Todos) :
    for index, tod in enumerate(todos) :
        if id == tod.id :
            todos[index] = updated_todo
            return {
                "message" : "todo updated successfully",
                "data" : updated_todo
            }
    return {
        "error" : "todos not found"
    }

@app.delete("/todos/{id}")
def deleteTodos(id: int) :
    for index, todo in enumerate(todos) :
        if id == todo.id :
            todos.pop(index)
            return {
                "message" : "todos delete successfully"
            }
    return {
        "error" : "todo not found"
    }