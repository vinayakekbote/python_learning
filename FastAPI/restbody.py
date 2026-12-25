from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Users(BaseModel) :
    name :str
    id :int

@app.post("/addUsers")
def createUser(user: Users) :
    return {
        "message" : "user created",
        "data" : user
    }
