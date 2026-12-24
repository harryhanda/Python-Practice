from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
#import os
#from dotenv import load_dotenv
#using the config method 
from config import settings

#load_dotenv()

app = FastAPI()
#allowed origins
# origins = os.getenv("ORIGINS") # use the Environmnental variable using dotenv file
origins = settings.ORIGINS #config method 
app.add_middleware(CORSMiddleware,
allow_origins = origins,
allow_credentials = True,
allow_methods = ["*"],
allow_headers = ["*"])

@app.get("/")
def home():
    return{
        "message":"One Day"
    }
   
