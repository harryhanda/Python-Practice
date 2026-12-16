from fastapi import Depends, FastAPI, HTTPException,Header

app = FastAPI()

def verify_token(token : str = Header(None)):
    if token != "MySecretToken":
        raise HTTPException(status_code = 401, detail = "User UnAuthorised")
    return{
         "User" : "Authorised"
    }
@app.get("/user_data")
def secure_data(user = Depends(verify_token)):
    return {
        "message":"Secure data",
        "data" : user
    }

