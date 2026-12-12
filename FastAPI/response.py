from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

users = []

class User(BaseModel):
    name :str
    age : int
    password: str

class UserResponse(BaseModel):
    name : str
    age : int

class UsersResponse(BaseModel):
    Users : list[UserResponse]

@app.post("/users")
def create_user(user : User):
    users.append(user)
    return{ "data": user}

@app.get("/users", response_model = UsersResponse)
def get_Users():
    return {"Users": users}

@app.get("/users/{user_id}", response_model = UserResponse)
def get_User(user_id : int = 0):
        if  0 <= user_id < len(users):
            return users[user_id]
