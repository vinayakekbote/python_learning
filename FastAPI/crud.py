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