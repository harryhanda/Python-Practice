from fastapi import FastAPI, HTTPException,Request
from fastapi.responses import JSONResponse

app = FastAPI()

#custom excepton
class UserNotFoundException(Exception):
    def __init__(self,name:str):
         self.name = name

@app.exception_handler(UserNotFoundException)
def User_not_found( request : Request, exc : UserNotFoundException):
         return JSONResponse(
          status_code = 404,
          content={
               "status": " error",
               "message":f"user {exc.name} not found"
          }
          )

@app.get("/user/{name}")
def get_user(name:str):
     if name != "Harry":
          raise UserNotFoundException(name)
     return {
        "message": f"Hello {name}"
    }