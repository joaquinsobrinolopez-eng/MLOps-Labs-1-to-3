"""Unit tests for the image processing logic module."""

import pytest
from PIL import Image
from mylib.image_processor import (
    CLASS_NAMES,
    convert_to_grayscale,
    predict_image_class,
    resize_image,
    rotate_image,
)


@pytest.fixture(name="sample_image")
def fixture_sample_image() -> Image.Image:
    """Create a sample RGB image in memory for testing."""
    return Image.new("RGB", (100, 80), color="blue")


def test_predict_image_class_valid(sample_image):
    """Test that predict_image_class returns a valid class from CLASS_NAMES."""
    prediction = predict_image_class(sample_image)
    assert prediction in CLASS_NAMES


def test_predict_image_class_invalid_input():
    """Test that predict_image_class raises ValueError on invalid input."""
    with pytest.raises(ValueError):
        predict_image_class("not_an_image")


def test_resize_image_valid(sample_image):
    """Test resizing an image to valid positive dimensions."""
    resized = resize_image(sample_image, 50, 40)
    assert resized.size == (50, 40)


@pytest.mark.parametrize("width,height", [(0, 50), (50, 0), (-10, 20), (20, -5)])
def test_resize_image_invalid_dimensions(sample_image, width, height):
    """Test that resize_image raises ValueError for non-positive dimensions."""
    with pytest.raises(ValueError):
        resize_image(sample_image, width, height)


def test_resize_image_invalid_input():
    """Test that resize_image raises ValueError on invalid image input."""
    with pytest.raises(ValueError):
        resize_image(None, 50, 50)


def test_convert_to_grayscale_valid(sample_image):
    """Test converting an image to grayscale mode 'L'."""
    gray = convert_to_grayscale(sample_image)
    assert gray.mode == "L"
    assert gray.size == sample_image.size


def test_convert_to_grayscale_invalid_input():
    """Test that convert_to_grayscale raises ValueError on invalid input."""
    with pytest.raises(ValueError):
        convert_to_grayscale(123)


def test_rotate_image_valid(sample_image):
    """Test rotating an image by 90 degrees swaps its dimensions."""
    rotated = rotate_image(sample_image, 90)
    assert rotated.size == (80, 100)


def test_rotate_image_invalid_input():
    """Test that rotate_image raises ValueError on invalid input."""
    with pytest.raises(ValueError):
        rotate_image("invalid", 45)
