"""Integration tests for the Command Line Interface."""

from click.testing import CliRunner
from PIL import Image
import pytest
from cli.cli import cli


@pytest.fixture(name="runner")
def fixture_runner() -> CliRunner:
    """Provide a Click CliRunner instance."""
    return CliRunner()


@pytest.fixture(name="temp_image_path")
def fixture_temp_image_path(tmp_path) -> str:
    """Create a temporary JPEG image file and return its path."""
    img_path = tmp_path / "test_input.jpg"
    img = Image.new("RGB", (60, 40), color="red")
    img.save(img_path, format="JPEG")
    return str(img_path)


def test_cli_predict_success(runner, temp_image_path):
    """Test the predict CLI command with a valid image."""
    result = runner.invoke(cli, ["predict", temp_image_path])
    assert result.exit_code == 0
    assert "Predicted class:" in result.output


def test_cli_predict_invalid_image(runner, tmp_path):
    """Test the predict CLI command with a corrupted file."""
    bad_file = tmp_path / "corrupt.jpg"
    bad_file.write_text("not an image", encoding="utf-8")
    result = runner.invoke(cli, ["predict", str(bad_file)])
    assert result.exit_code != 0
    assert "Error processing image" in result.output


def test_cli_resize_success(runner, temp_image_path, tmp_path):
    """Test the resize CLI command with valid parameters."""
    output_path = tmp_path / "resized.jpg"
    result = runner.invoke(
        cli,
        [
            "resize",
            temp_image_path,
            "--width",
            "30",
            "--height",
            "20",
            "--output",
            str(output_path),
        ],
    )
    assert result.exit_code == 0
    assert output_path.exists()
    with Image.open(output_path) as img:
        assert img.size == (30, 20)


def test_cli_resize_invalid_dimensions(runner, temp_image_path, tmp_path):
    """Test the resize CLI command with negative dimensions."""
    output_path = tmp_path / "resized_fail.jpg"
    result = runner.invoke(
        cli,
        [
            "resize",
            temp_image_path,
            "--width",
            "-10",
            "--height",
            "20",
            "--output",
            str(output_path),
        ],
    )
    assert result.exit_code != 0
    assert "Error resizing image" in result.output


def test_cli_grayscale_success(runner, temp_image_path, tmp_path):
    """Test the grayscale CLI command."""
    output_path = tmp_path / "gray.jpg"
    result = runner.invoke(
        cli, ["grayscale", temp_image_path, "--output", str(output_path)]
    )
    assert result.exit_code == 0
    assert output_path.exists()


def test_cli_rotate_success(runner, temp_image_path, tmp_path):
    """Test the rotate CLI command."""
    output_path = tmp_path / "rotated.jpg"
    result = runner.invoke(
        cli,
        ["rotate", temp_image_path, "--angle", "90", "--output", str(output_path)],
    )
    assert result.exit_code == 0
    assert output_path.exists()
