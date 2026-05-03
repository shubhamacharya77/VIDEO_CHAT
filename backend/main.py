from fastapi import FastAPI,HTTPException,status
from router.user_query import router as user_query
from router.video_upload import router as video_upload
app = FastAPI(title="Video Chat API")
app.include_router(user_query)
app.include_router(video_upload)

@app.get("/",status_code=status.HTTP_200_OK)
async def healthCheck() -> dict[str, str]:
    try:
        return {"message": "server is running !"}
    except HTTPException as e:
        return{"message":e}
