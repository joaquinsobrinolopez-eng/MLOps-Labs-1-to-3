[![CI](https://github.com/joaquinsobrinolopez-eng/MLOps-Labs-1-to-3/actions/workflows/CI.yml/badge.svg)](https://github.com/joaquinsobrinolopez-eng/MLOps-Labs-1-to-3/actions/workflows/CI.yml)

# MLOps-Labs-1-to-3
First laboratory assignment for the MLOps subject. This project implements an incremental machine learning application skeleton featuring:

- **Core Logic (`mylib`)**: Image classification (random baseline) and preprocessing utilities (`resize`, `grayscale`, `rotate`) built with Pillow.
- **Command Line Interface (`cli`)**: Interactive CLI powered by `click`.
- **REST API (`api`)**: Web service built with `FastAPI`, including interactive Swagger documentation (`/docs`), an HTML landing page (`/`), and a `/health` endpoint.
- **Automated Testing (`tests`)**: Unit and integration tests with `pytest` and `TestClient`.
- **Continuous Integration (`.github/workflows/CI.yml`)**: Automated format checking (`black`), linting (`pylint`), and testing via GitHub Actions and `Makefile`.