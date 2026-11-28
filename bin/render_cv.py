#!/usr/bin/env python3
"""Render the portfolio CV from the checked-out source before building the site."""

from pathlib import Path
import subprocess
import sys
import tempfile


def main():
    root = Path(__file__).resolve().parent.parent
    with tempfile.NamedTemporaryFile(
        dir=root / "_data", prefix="rendercv-input-", suffix=".yaml", delete=False
    ) as temporary_input:
        prepared = Path(temporary_input.name)

    try:
        subprocess.run(
            [
                sys.executable,
                str(root / "bin/prepare_rendercv.py"),
                str(root / "_data/cv.yml"),
                str(prepared),
            ],
            cwd=root,
            check=True,
        )
        subprocess.run(
            [
                sys.executable,
                "-m",
                "rendercv",
                "render",
                str(prepared),
                "--settings",
                str(root / "assets/rendercv/settings.yaml"),
                "--design",
                str(root / "assets/rendercv/design.yaml"),
                "--locale-catalog",
                str(root / "assets/rendercv/locale.yaml"),
            ],
            cwd=root,
            check=True,
        )
        # Typst sources are intermediate build output; publish only the PDF.
        for source in (root / "assets/rendercv/rendercv_output").glob("*.typ"):
            source.unlink()
    finally:
        prepared.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
