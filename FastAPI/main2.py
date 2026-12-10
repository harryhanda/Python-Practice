from fastapi import FastAPI

app = FastAPI()

#home 
@app.get("/")
def home():
    return {"message": "Hello my name is Harinder singh"}

#about
@app.get("/about")
def about():
    return {"message" : "I am 21 years old"}

#users_details
@app.get("/users/{user_id}")
def get_user(user_id: int):
     return {"user_id" : user_id}