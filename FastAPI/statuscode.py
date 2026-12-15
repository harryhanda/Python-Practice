from fastapi import FastAPI, status, HTTPException

app = FastAPI()
#using status code in response
@app.post("/user", status_code = status.HTTP_201_CREATED)
def create_user():
    return{"message":"User created"
           }

#custom responses
@app.get("/users")
def get_user():
    return{"message":"User data fetched",
           "status_code": "success",
           "data":{
               "name":"Harry",
               "age" : 21
           }
           }

#error handling with HTTPException
@app.get("/user")
def get_user(user_id: int):
    if user_id != 1:
        raise HTTPException(status_code = 404 , detail = "User not found")
    return{
        "message":"User data fetched",
        "data":{
            "name":"Harry",
            "age" : 21
        }
    }