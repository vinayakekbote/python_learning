from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import engine, Base, SessionLocal
from models import Student
from schemas import StudentCreate

app = FastAPI()

#create database table
Base.metadata.create_all(bind=engine)

def get_db() :
    db = SessionLocal()
    try :
        yield db
    finally :
        db.close()

@app.post("/createStudent")
def createStudent(stud: StudentCreate, db: Session = Depends(get_db)) :
    new_stud = Student(
        name = stud.name,
        email = stud.email
    )

    db.add(new_stud)
    db.commit()
    db.refresh(new_stud)
    return new_stud