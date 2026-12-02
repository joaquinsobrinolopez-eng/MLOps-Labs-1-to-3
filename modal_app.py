"""Modal deployment configuration for the FastAPI backend."""

import modal

app = modal.App("mlops-image-classifier-api")

image = modal.Image.from_dockerfile("Dockerfile")


@app.function(image=image)
@modal.asgi_app()
def serve():
    """Serve the FastAPI application on Modal."""
    from api.api import app as fastapi_app  # pylint: disable=import-outside-toplevel

    return fastapi_app
