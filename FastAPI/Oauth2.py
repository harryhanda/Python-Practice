from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from passlib.context import CryptContext
from jose import jwt, JWTError
from datetime import datetime, timedelta, timezone
from fastapi import FastAPI, HTTPException, Depends

app = FastAPI()

SECRET_KEY = "mysecretkey"
ALGORITHM = "HS256"
Access_Token_Expire_minutes = 30

#password Hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

#Outh setup
Outh2_schema = OAuth2PasswordBearer(tokenUrl="/login")

#Dummy db
fake_user_DB = {"admin":{
              "username": "admin",
              "hash_pass" : pwd_context.hash("1234")
               }}

#hash password
def hash_pass(password:str):
    return pwd_context.hash(password)

#verify password
def verify_pass(plain_pass,hash_pass):
    return pwd_context.verify(plain_pass,hash_pass)

#create token
def create_token(data:dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=Access_Token_Expire_minutes)
    to_encode.update({"exp":expire})
    token = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return token

#gen token
@app.post("/login")
def login(form_data : OAuth2PasswordRequestForm = Depends()):
    user = fake_user_DB.get(form_data.username)
    if not user or not verify_pass(form_data.password, user["hash_pass"]):
        raise HTTPException(status_code = 401,
                            detail = "User's name or password is incorrect")
    access_token = create_token({"sub": form_data.username})
    return{
        "access_token" : access_token,
        "token_type" : "Bearer"
    }

#verify token
def verify_token(token : str = Depends(Outh2_schema)):
    try: 
     payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
     username: str = payload.get("sub")
     if username is None:
         raise HTTPException(status_code = 401,
                             detail = "Invalid token")
     return username
    except JWTError:
        raise HTTPException(status_code = 401,
                            detail = "Invalid token")

#protected route
@app.get("/protected")
def protected_page(username : str = Depends(verify_token)):
    return {
        "message": "Protected user information is accessed",
        "User" : username
    }