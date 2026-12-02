"""Integration tests for the FastAPI application."""

import io
from pathlib import Path
from fastapi.testclient import TestClient
from PIL import Image
import pytest
from api.api import app
from mylib.image_processor import CLASS_NAMES


@pytest.fixture(name="client")
def fixture_client() -> TestClient:
    """Provide a FastAPI TestClient instance."""
    return TestClient(app)


def _get_sample_image_bytes() -> io.BytesIO:
    """Load tests/sample.jpg (or create one in memory) as a JPEG byte buffer."""
    sample_path = Path(__file__).resolve().parent / "sample.jpg"
    if sample_path.exists():
        with Image.open(sample_path) as img:
            rgb_img = img.convert("RGB")
            img_bytes = io.BytesIO()
            rgb_img.save(img_bytes, format="JPEG")
            img_bytes.seek(0)
            return img_bytes

    img = Image.new("RGB", (60, 60), color="green")
    img_bytes = io.BytesIO()
    img.save(img_bytes, format="JPEG")
    img_bytes.seek(0)
    return img_bytes


def test_home_endpoint(client):
    """Test that the root endpoint returns the HTML welcome page."""
    response = client.get("/")
    assert response.status_code == 200
    assert "Welcome to the Image Classifier & Processor API" in response.text


def test_health_endpoint(client):
    """Test the health check endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_predict_endpoint_success(client):
    """Test /predict with a valid JPEG image."""
    img_bytes = _get_sample_image_bytes()
    response = client.post(
        "/predict",
        files={"file": ("sample.jpg", img_bytes, "image/jpeg")},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["filename"] == "sample.jpg"
    assert body["predicted_class"] in CLASS_NAMES


def test_predict_endpoint_invalid_file(client):
    """Test /predict with non-image bytes returns 400."""
    bad_bytes = io.BytesIO(b"this is not an image")
    response = client.post(
        "/predict",
        files={"file": ("bad.txt", bad_bytes, "text/plain")},
    )
    assert response.status_code == 400


def test_resize_endpoint_success(client):
    """Test /resize with valid image and form dimensions."""
    img_bytes = _get_sample_image_bytes()
    response = client.post(
        "/resize",
        files={"file": ("sample.jpg", img_bytes, "image/jpeg")},
        data={"width": "40", "height": "30"},
    )
    assert response.status_code == 200
    assert response.headers["content-type"] == "image/jpeg"
    with Image.open(io.BytesIO(response.content)) as output_img:
        assert output_img.size == (40, 30)


def test_resize_endpoint_invalid_dimensions(client):
    """Test /resize with non-positive dimensions returns 400."""
    img_bytes = _get_sample_image_bytes()
    response = client.post(
        "/resize",
        files={"file": ("sample.jpg", img_bytes, "image/jpeg")},
        data={"width": "0", "height": "30"},
    )
    assert response.status_code == 400


def test_resize_endpoint_non_numeric_params(client):
    """Test /resize with non-numeric form data returns 422."""
    img_bytes = _get_sample_image_bytes()
    response = client.post(
        "/resize",
        files={"file": ("sample.jpg", img_bytes, "image/jpeg")},
        data={"width": "abc", "height": "30"},
    )
    assert response.status_code == 422


def test_grayscale_endpoint_success(client):
    """Test /grayscale with a valid image."""
    img_bytes = _get_sample_image_bytes()
    response = client.post(
        "/grayscale",
        files={"file": ("sample.jpg", img_bytes, "image/jpeg")},
    )
    assert response.status_code == 200
    assert response.headers["content-type"] == "image/jpeg"


def test_rotate_endpoint_success(client):
    """Test /rotate with a valid image and angle."""
    img_bytes = _get_sample_image_bytes()
    response = client.post(
        "/rotate",
        files={"file": ("sample.jpg", img_bytes, "image/jpeg")},
        data={"angle": "45"},
    )
    assert response.status_code == 200
    assert response.headers["content-type"] == "image/jpeg"
