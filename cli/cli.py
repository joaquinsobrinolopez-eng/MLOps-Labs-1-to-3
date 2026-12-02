"""Command Line Interface for image processing and classification."""

import click
from PIL import Image, UnidentifiedImageError
from mylib.image_processor import (
    predict_image_class,
    resize_image,
    convert_to_grayscale,
    rotate_image,
)


@click.group()
def cli():
    """CLI tool for image classification and preprocessing."""


@cli.command("predict")
@click.argument("image_path", type=click.Path(exists=True))
def predict_cmd(image_path: str):
    """Predict the class of an image."""
    try:
        with Image.open(image_path) as img:
            predicted_class = predict_image_class(img)
        click.echo(f"Predicted class: {predicted_class}")
    except (UnidentifiedImageError, OSError, ValueError) as exc:
        raise click.ClickException(f"Error processing image: {exc}") from exc


@cli.command("resize")
@click.argument("image_path", type=click.Path(exists=True))
@click.option("--width", "-w", type=int, required=True, help="Target width in pixels.")
@click.option(
    "--height", "-h", type=int, required=True, help="Target height in pixels."
)
@click.option(
    "--output",
    "-o",
    type=click.Path(),
    default="resized_output.jpg",
    help="Output file path.",
)
def resize_cmd(image_path: str, width: int, height: int, output: str):
    """Resize an image to the specified width and height."""
    try:
        with Image.open(image_path) as img:
            resized_img = resize_image(img, width, height)
            resized_img.save(output)
        click.echo(f"Image resized to {width}x{height} and saved to {output}")
    except (UnidentifiedImageError, OSError, ValueError) as exc:
        raise click.ClickException(f"Error resizing image: {exc}") from exc


@cli.command("grayscale")
@click.argument("image_path", type=click.Path(exists=True))
@click.option(
    "--output",
    "-o",
    type=click.Path(),
    default="grayscale_output.jpg",
    help="Output file path.",
)
def grayscale_cmd(image_path: str, output: str):
    """Convert an image to grayscale."""
    try:
        with Image.open(image_path) as img:
            gray_img = convert_to_grayscale(img)
            gray_img.save(output)
        click.echo(f"Image converted to grayscale and saved to {output}")
    except (UnidentifiedImageError, OSError, ValueError) as exc:
        raise click.ClickException(f"Error converting image: {exc}") from exc


@cli.command("rotate")
@click.argument("image_path", type=click.Path(exists=True))
@click.option(
    "--angle", "-a", type=float, required=True, help="Rotation angle in degrees."
)
@click.option(
    "--output",
    "-o",
    type=click.Path(),
    default="rotated_output.jpg",
    help="Output file path.",
)
def rotate_cmd(image_path: str, angle: float, output: str):
    """Rotate an image by a given angle."""
    try:
        with Image.open(image_path) as img:
            rotated_img = rotate_image(img, angle)
            rotated_img.save(output)
        click.echo(f"Image rotated by {angle} degrees and saved to {output}")
    except (UnidentifiedImageError, OSError, ValueError) as exc:
        raise click.ClickException(f"Error rotating image: {exc}") from exc


if __name__ == "__main__":
    cli()
