from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

Users = []
class User(BaseModel):
    name : str
    age : int

#path + query + body combo
@app.post("/Users")
def create_User(user: User):
    Users.append(user)
    return {"data" : user} 

@app.put("/Users/{user_id}")
def update_user(user_id: int, user: User, notify : bool = False):
    if 0 <= user_id < len(Users):
        Users[user_id] = user
        notify = notify
        return {
            "message": "User Updated Successfully",
            "data": user,
            "notify": notify
        }
        
