"""FastAPI application for image classification and preprocessing."""

import io
from pathlib import Path
from fastapi import FastAPI, File, Form, HTTPException, Request, UploadFile
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.templating import Jinja2Templates
from PIL import Image, UnidentifiedImageError
import uvicorn

from mylib.image_processor import (
    convert_to_grayscale,
    predict_image_class,
    resize_image,
    rotate_image,
)

app = FastAPI(
    title="Image Classifier and Processor API",
    description="API to classify and preprocess images using mylib.image_processor",
    version="1.0.0",
)

BASE_DIR = Path(__file__).resolve().parent.parent
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))


def _read_uploaded_image(file: UploadFile) -> Image.Image:
    """Helper function to read and validate an uploaded image file."""
    try:
        contents = file.file.read()
        image = Image.open(io.BytesIO(contents))
        image.load()
        return image
    except (UnidentifiedImageError, OSError) as exc:
        raise HTTPException(
            status_code=400, detail="Invalid or corrupted image file."
        ) from exc


def _image_to_streaming_response(
    image: Image.Image, img_format: str = "JPEG"
) -> StreamingResponse:
    """Helper function to convert a PIL Image into a StreamingResponse."""
    img_bytes = io.BytesIO()
    if img_format.upper() == "JPEG" and image.mode not in ("RGB", "L"):
        image = image.convert("RGB")
    image.save(img_bytes, format=img_format)
    img_bytes.seek(0)
    media_type = f"image/{img_format.lower()}"
    return StreamingResponse(img_bytes, media_type=media_type)


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    """Render the home page."""
    return templates.TemplateResponse(request=request, name="home.html")


@app.get("/health")
def health():
    """Health check endpoint."""
    return {"status": "ok"}


@app.post("/predict")
def predict(file: UploadFile = File(...)):
    """Predict the class of an uploaded image."""
    image = _read_uploaded_image(file)
    try:
        predicted_class = predict_image_class(image)
        return {"filename": file.filename, "predicted_class": predicted_class}
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/resize")
def resize(
    file: UploadFile = File(...),
    width: int = Form(...),
    height: int = Form(...),
):
    """Resize an uploaded image to the given width and height."""
    image = _read_uploaded_image(file)
    try:
        resized_image = resize_image(image, width, height)
        return _image_to_streaming_response(resized_image)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/grayscale")
def grayscale(file: UploadFile = File(...)):
    """Convert an uploaded image to grayscale."""
    image = _read_uploaded_image(file)
    try:
        gray_image = convert_to_grayscale(image)
        return _image_to_streaming_response(gray_image)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/rotate")
def rotate(
    file: UploadFile = File(...),
    angle: float = Form(...),
):
    """Rotate an uploaded image by a given angle in degrees."""
    image = _read_uploaded_image(file)
    try:
        rotated_image = rotate_image(image, angle)
        return _image_to_streaming_response(rotated_image)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


if __name__ == "__main__":
    uvicorn.run("api.api:app", host="0.0.0.0", port=8000, reload=True)
