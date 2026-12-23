from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.staticfiles import StaticFiles
import os
import shutil

app  = FastAPI()

#Create a folder if not exists
UPLOAD = "uploads"
if not os.path.exists(UPLOAD):
    os.makedirs(UPLOAD)

#setup for the staticfile
app.mount("/uploads",StaticFiles(directory = UPLOAD), name ="uploads")

#upload file api
@app.post("/uploads")
def upload_file(file : UploadFile = File(...)):
    filename = file.filename
    file_path = os.path.join(UPLOAD,filename)
    if not filename:
        raise HTTPException(status_code = 400,
                            detail = "File is not selected")
    with open(file_path,"wb") as buffer:
        shutil.copyfileobj(file.file,buffer)
     
    return{"message" : "file is uploaded",
        "file_URL" : f"http://127.0.0.1:8000/uploads/{filename}"
     }

#create a get API
@app.get("/uploads/{filename}")
def get_file(filename : str):
   file_path = os.path.join(UPLOAD,filename)
   if not filename:
      raise HTTPException(status_code = 400,
                        detail = "File is not selected")
   return{
      "file_URL" : f"http://127.0.0.1:8000/uploads/{filename}"
   }

#testing api
@app.get("/")
def home():
   return{
      "message": " file upload API  is running"
   }