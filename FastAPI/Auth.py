from jose import jwt
from datetime import datetime, timedelta, timezone
from fastapi import FastAPI, Header, HTTPException, Depends

app = FastAPI()

SECRET_KEY = "mysecretkey"

ALGORITHM = "HS256"

#create token
def create_token(data:dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=30)
    to_encode.update({"exp":expire})
    token = jwt.encode(to_encode,SECRET_KEY,ALGORITHM)
    return token

#generate token
@app.post("/login")
def login(username:str, password : str):
    if username != "Admin" and password != 1234:
        raise HTTPException(
            status_code = 401,
            detail = "User's name or password is incorrect"
        )
    token = create_token({"sub":username})
    return{
          "access token": token
    }

#Verify token 
def verify_token(token:str = Header(None)):
    try:
        Payload = jwt.decode(token,SECRET_KEY,[ALGORITHM])
        return Payload
    except:
        raise HTTPException(
            status_code = 401,
            detail = "token is not valid"
        )

#dummy user protect dashboard
@app.get("/secure_page")
def secure(user = Depends(verify_token)):
    return {
        "message":"secure data is available",
        "user" : user
    }
 