"""Unit tests for the Gradio GUI application."""

from unittest.mock import MagicMock, patch
from PIL import Image
import requests
from gui.app import classify_image


def test_classify_image_none():
    """Test classify_image when no image is provided."""
    result = classify_image(None)
    assert result == "Please upload an image first."


@patch("gui.app.requests.post")
def test_classify_image_success(mock_post):
    """Test classify_image returns the predicted class on a 200 response."""
    mock_response = MagicMock()
    mock_response.json.return_value = {"predicted_class": "cat"}
    mock_response.raise_for_status.return_value = None
    mock_post.return_value = mock_response

    sample_img = Image.new("RGB", (50, 50), color="blue")
    result = classify_image(sample_img)

    assert result == "cat"
    mock_post.assert_called_once()


@patch("gui.app.requests.post")
def test_classify_image_api_error(mock_post):
    """Test classify_image handles RequestException gracefully."""
    mock_post.side_effect = requests.RequestException("Connection refused")

    sample_img = Image.new("RGB", (50, 50), color="red")
    result = classify_image(sample_img)

    assert "Error connecting to API:" in result
