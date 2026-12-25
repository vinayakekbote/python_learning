from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home() :
    return {
        "message" : "This is my FastAPI"
    }

@app.get("/about")
def about() :
    return {
        "message" : "this is about page"
    }

@app.get("/users")
def users() :
    return {
        "users" : ["Vinayak", "Govind"]
    }

#Dynamic routes
#Path Parameter
@app.get("/getUsersId/{userId}")
def getUserId(userId :str) :
    return {
        "user_id" : userId
    }

#Query Parameter
@app.get("/items")
def getItems(name :str = None, price :int = 10) :
    return {
        "Item name" : name,
        "Item price" : price
    }