[![CI/CD](https://github.com/joaquinsobrinolopez-eng/MLOps-Labs-1-to-3/actions/workflows/CICD.yml/badge.svg)](https://github.com/joaquinsobrinolopez-eng/MLOps-Labs-1-to-3/actions/workflows/CICD.yml)

# MLOps-Labs-1-to-3

Incremental machine learning project for the MLOps subject, containerized and deployed to the cloud with a full CI/CD pipeline:

- **Core Logic (`mylib`)**: Image classification (random baseline) and preprocessing utilities (`resize`, `grayscale`, `rotate`) built with Pillow.
- **Command Line Interface (`cli`)**: Interactive CLI powered by `click`.
- **REST API (`api`)**: Web service built with `FastAPI`, including interactive Swagger documentation (`/docs`), an HTML landing page (`/`), and a `/health` endpoint.
- **Web Frontend (`gui`)**: Gradio user interface (`gui/app.py`) communicating with the backend API over HTTP.
- **Containerization (`Dockerfile`)**: Multi-stage Docker image published automatically to Docker Hub.
- **Cloud Deployment (`modal_app.py` & `gui_app.py`)**: Serverless hosting of both the FastAPI backend and Gradio frontend on Modal.
- **Automated Testing & CI/CD (`.github/workflows/CICD.yml`)**: Automated format checking (`black`), linting (`pylint`), testing (`pytest`), Docker smoke testing, image publishing, and continuous deployment via GitHub Actions.