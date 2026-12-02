"""Modal deployment configuration for the Gradio GUI frontend."""

import os
import modal

app = modal.App("mlops-image-classifier-gui")

gui_image = (
    modal.Image.debian_slim(python_version="3.13")
    .pip_install_from_requirements("gui/requirements.txt")
    .add_local_dir("gui", remote_path="/root/gui")
)


@app.function(
    image=gui_image,
    max_containers=1,
    env={"API_URL": os.environ.get("API_URL", "http://localhost:8000")},
)
@modal.asgi_app()
def ui():
    """Serve the Gradio interface as an ASGI app on Modal."""
    from fastapi import FastAPI  # pylint: disable=import-outside-toplevel
    import gradio as gr  # pylint: disable=import-outside-toplevel
    from gui.app import demo  # pylint: disable=import-outside-toplevel

    web_app = FastAPI()
    return gr.mount_gradio_app(web_app, demo, path="/")
