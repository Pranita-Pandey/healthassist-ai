from fastapi import APIRouter, UploadFile, File
from app.services.image_service import predict_image
import shutil

router = APIRouter()


@router.post("/upload-image")
def upload_image(file: UploadFile = File(...)):

    file_location = f"uploads/{file.filename}"

    with open(file_location, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    result = predict_image()

    return {
        "filename": file.filename,
        "prediction": result["prediction"],
        "confidence": result["confidence"]
    }