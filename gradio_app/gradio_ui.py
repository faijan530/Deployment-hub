import importlib.util
import os
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# Load root app.py explicitly so it doesn't collide with the app/ package
spec = importlib.util.spec_from_file_location("faizai_root_app", PROJECT_ROOT / "app.py")
root_app = importlib.util.module_from_spec(spec)
spec.loader.exec_module(root_app)

demo = root_app.demo
GRADIO_CSS = root_app.GRADIO_CSS

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", 7860)),
        footer_links=[],
        css=GRADIO_CSS,
    )
