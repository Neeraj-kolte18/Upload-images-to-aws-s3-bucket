from fastapi import FastAPI, UploadFile, File
from app.s3_service import upload_image
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import session
from app.database import get_db, engine, Base
from app.models import imageupload
from fastapi import Depends


Base.metadata.create_all(bind = engine)
app = FastAPI()

@app.get("/")
async def read_index():
    return FileResponse("static/index.html")

@app.post("/upload")
def upload(file: UploadFile = File(...),db: session = Depends(get_db)):
    image_url = upload_image(file)

    new_image = imageupload(filename = file.filename,image_url = image_url)
    db.add(new_image)
    db.commit()
    db.refresh(new_image)

    return {
        "message": "Uploaded successfully",
        "url": image_url,
        "id": new_image.id
    }