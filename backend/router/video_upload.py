from fastapi import APIRouter,UploadFile,File ,status,HTTPException
from service.vectorDB import VectorStore
from pydantic import BaseModel
from service.transcript import Transcript
import os 
import shutil
import subprocess
router=APIRouter()


@router.post("/video_upload",status_code=status.HTTP_200_OK)
async def video_upload(video:UploadFile=File(...)):

    #check if video were not send....
    allowed_extensions = (".mp4", ".mov", ".avi", ".mkv")
    if not video.filename.lower().endswith(allowed_extensions):
        raise HTTPException(status_code=status.HTTP_406_NOT_ACCEPTABLE,detail="only video format is allowed")
    
    # save vidoe in local 
    file_path=os.path.join("media", video.filename)
    with open(file_path,"wb") as buffer:
        shutil.copyfileobj(video.file, buffer)

    base_name=os.path.splitext(video.filename)[0]
    #extract audi
    try:
        command = [
        "ffmpeg",
        "-i", file_path,
        "-ar", "16000",     
        "-ac", "1",         
        "-c:a", "pcm_s16le",
        f"media/{base_name}.wav"
        ]
        subprocess.run(command, check=True)
        audio_path=f"media/{base_name}.wav"
        chunks=list(Transcript().script_model(audio_path))

        #vector store creation 
        db=VectorStore().createDB(chunks)
        return {
             "response":db
        }
    except subprocess.CalledProcessError:
            return {"error": "Failed to extract audio"}
        
