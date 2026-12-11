from fastapi import FastAPI

app = FastAPI()

#post request body
@app.post("/create_user")
def create_user(name : str, age : int):
    return{"user created"
           "name" : name, "age" : age
    }

#using dictionary as request body
@app.post("/user")
def create_userdist(user : dict):
    return{"user created ": user}

#using pydantic model as request body
from pydantic import BaseModel

class User(BaseModel):
    name : str
    age : int
@app.post("/user_details")
def create_user0(user : User):
    return {"User_created" :user}