from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import engine, SessionLocal, Base
from models import User
from schemas import UserCreate

app = FastAPI()

#create database tables
Base.metadata.create_all(bind=engine)

#database dependancy
def get_db():
    db = SessionLocal()

    try :
        yield db
    finally :
        db.close()

#post api create
@app.post("/users")
def create_user(user: UserCreate, db:Session = Depends(get_db)):
    new_user = User(
        name = user.name,
        email = user.email
    )

    db.add(new_user)

    db.commit()

    db.refresh(new_user)

    return new_user