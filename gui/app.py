"""Gradio frontend application for image classification."""

import io
import os
import gradio as gr
from PIL import Image
import requests

API_URL = os.environ.get("API_URL", "http://localhost:8000")


def classify_image(image: Image.Image) -> str:
    """Send an image to the FastAPI /predict endpoint and return the predicted class."""
    if image is None:
        return "Please upload an image first."

    img_bytes = io.BytesIO()
    rgb_image = image.convert("RGB")
    rgb_image.save(img_bytes, format="JPEG")
    img_bytes.seek(0)

    try:
        response = requests.post(
            f"{API_URL.rstrip('/')}/predict",
            files={"file": ("image.jpg", img_bytes, "image/jpeg")},
            timeout=90,
        )
        response.raise_for_status()
        data = response.json()
        return str(data.get("predicted_class", "Unknown"))
    except requests.RequestException as exc:
        return f"Error connecting to API: {exc}"


demo = gr.Interface(
    fn=classify_image,
    inputs=gr.Image(type="pil", label="Upload an image"),
    outputs=gr.Textbox(label="Predicted Class"),
    title="Image Classifier",
    description="Upload an image to predict its class using the backend FastAPI service.",
)

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", "7860")),
    )
