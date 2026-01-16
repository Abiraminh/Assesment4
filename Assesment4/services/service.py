from database.db import  UPLOAD_DIR
from fastapi import APIRouter,UploadFile,File
import mimetypes
import shutil
import os
router = APIRouter()

def upload_file(file: UploadFile = File(...)):
    file_path=os.path.join(UPLOAD_DIR,file.filename)
    with open(file_path,"wb") as buffer:
        shutil.copyfileobj(file.file,buffer)
    return{"message":"File uploaded successfully"}
