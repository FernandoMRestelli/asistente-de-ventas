"""Regenera las utilidades CSS de la demo desde la única plantilla operativa (requiere Node/npx)."""

import re
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "frontend/src/Dashboard/index.html"
OUTPUT = ROOT / "frontend/src/Demo/dashboard-utilities.css"


def main():
    source = SOURCE.read_text()
    config = re.findall(r"<script>(.*?)</script>", source, flags=re.S)[0]
    with tempfile.TemporaryDirectory(prefix="demo-dashboard-css-") as folder:
        folder = Path(folder)
        config_path = folder / "config.cjs"
        config_path.write_text(config.replace("tailwind.config =", "module.exports ="))
        input_path = folder / "input.css"
        input_path.write_text("@tailwind base;\n@tailwind components;\n@tailwind utilities;\n")
        subprocess.run(
            [
                "npx",
                "--yes",
                "tailwindcss@3.4.17",
                "-i",
                str(input_path),
                "-o",
                str(OUTPUT),
                "-c",
                str(config_path),
                "--content",
                str(SOURCE),
                "--minify",
            ],
            check=True,
        )


if __name__ == "__main__":
    main()
