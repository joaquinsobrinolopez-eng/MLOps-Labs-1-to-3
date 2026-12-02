"""Image processing and classification logic module."""

import random
from PIL import Image, ImageOps

CLASS_NAMES = ["cat", "dog", "bird", "car", "tree"]


def predict_image_class(image: Image.Image) -> str:
    """Predict the class of a given image randomly from predefined classes."""
    if not isinstance(image, Image.Image):
        raise ValueError("Input must be a valid PIL Image object.")
    return random.choice(CLASS_NAMES)


def resize_image(image: Image.Image, width: int, height: int) -> Image.Image:
    """Resize an image to the specified width and height."""
    if not isinstance(image, Image.Image):
        raise ValueError("Input must be a valid PIL Image object.")
    if width <= 0 or height <= 0:
        raise ValueError("Width and height must be positive integers.")
    return image.resize((width, height))


def convert_to_grayscale(image: Image.Image) -> Image.Image:
    """Convert an image to grayscale."""
    if not isinstance(image, Image.Image):
        raise ValueError("Input must be a valid PIL Image object.")
    return ImageOps.grayscale(image)


def rotate_image(image: Image.Image, angle: float) -> Image.Image:
    """Rotate an image by a given angle in degrees."""
    if not isinstance(image, Image.Image):
        raise ValueError("Input must be a valid PIL Image object.")
    return image.rotate(angle, expand=True)
