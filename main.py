from fastapi import FastAPI, UploadFile, File
from app.s3_service import upload_image
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles


app = FastAPI()

@app.get("/")
async def read_index():
    return FileResponse("static/index.html")

@app.post("/upload")
def upload(file: UploadFile = File(...)):
    image_url = upload_image(file)
    return {
        "message": "Uploaded successfully",
        "url": image_url
    }