"""Prepare the static site from the compiled pack and the official Web template."""

import json
from pathlib import Path
import sys
from zipfile import ZipFile


def main():
    archive_path = Path(sys.argv[1])
    site = Path("site")
    with ZipFile(archive_path) as archive:
        web_template = archive.read("templates/web_nothreads_release.zip")

    template_path = archive_path.with_name("web_nothreads_release.zip")
    template_path.write_bytes(web_template)
    with ZipFile(template_path) as template:
        html = template.read("godot.html").decode("utf-8")
        for extension in ("js", "wasm"):
            (site / f"index.{extension}").write_bytes(template.read(f"godot.{extension}"))

    config = {
        "args": [],
        "canvasResizePolicy": 2,
        "ensureCrossOriginIsolationHeaders": False,
        "executable": "index",
        "focusCanvas": True,
        "gdextensionLibs": [],
        "fileSizes": {
            name: (site / name).stat().st_size for name in ("index.pck", "index.wasm")
        },
    }
    values = {
        "$GODOT_URL": "index.js",
        "$GODOT_PROJECT_NAME": "Terrible Movers",
        "$GODOT_HEAD_INCLUDE": "",
        "$GODOT_CONFIG": json.dumps(config),
        "$GODOT_SPLASH_COLOR": "#19313a",
        "$GODOT_THREADS_ENABLED": "false",
    }
    html = "\n".join(
        line for line in html.splitlines() if '<img id="status-splash"' not in line
    )
    for token, replacement in values.items():
        html = html.replace(token, replacement)
    if "$GODOT_" in html:
        raise RuntimeError("Unresolved token in the Godot template")
    (site / "index.html").write_text(html + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
