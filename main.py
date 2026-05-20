from idlelib.query import Query

from fastapi import FastAPI, Query
from typing import List

from sqlalchemy.orm import Session

app = FastAPI()

# @app.get("/")
# def read():
#     return {"msg": "Hello world"}
#
# @app.get("/users")
# def read_users():
#     return ["A", "B"]

#
# @app.post("/create-user")
# def create_user():
#     return {"status":"User created"}
#
# @app.get("/user/{user_id}")
# def get_one_user(user_id : int):
#     return {"user_id": user_id}

@app.get("/search")
def search(name : str):
    return {"name": name}

@app.get("/products")
def products(age:int, name: List[str] = Query(...)):
    return {"names" : name,
            "age": age}

from pydantic import BaseModel

class UserCreate(BaseModel):
    name: str
    age: int

# @app.post("/users")
# def create_user(user: User):
#     return user
#
#
# class Userout(BaseModel):
#     name: str
#
# @app.get("/users", response_model=Userout)
# def read_users():
#     return {
#         "name": "shivakrishna",
#         "password": "shiva123"
#     }

#
# from fastapi import status
# @app.post("/user",status_code=status.HTTP_201_CREATED)
# def create_user():
#     return {"message": "user created"}

from fastapi import Depends

# def get_db():
#     return "DB connection"
#
# @app.get("/")
# def home(db = Depends(get_db)):
#     return {"db": db}

@app.get("/")
async def root():
    return {"message": "async"}

from database import engine
from models import Base,User
Base.metadata.create_all(bind=engine)


from database import sessionLocal, engine
from sqlalchemy.orm import Session
from fastapi import Depends
from schemas import UserCreate

def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/user")
def create_user(user: UserCreate, db:Session = Depends(get_db)):
    db_user = User(
        name=user.name,
        age=user.age
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user




