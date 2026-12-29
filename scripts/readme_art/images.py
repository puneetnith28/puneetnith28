"""Embeds pictures and tool logos so every panel stays a single self-contained file."""

import base64
import json
from functools import cache
from pathlib import Path

IMAGE_DIR = Path(__file__).resolve().parent.parent / "images"
ICON_FILE = Path(__file__).resolve().parent / "icons.json"
MIME_TYPES = {".jpg": "image/jpeg", ".webp": "image/webp"}
ICON_GRID = 24


@cache
def data_uri(filename: str) -> str:
    path = IMAGE_DIR / filename
    return f"data:{MIME_TYPES[path.suffix]};base64,{base64.b64encode(path.read_bytes()).decode()}"


@cache
def _icons() -> dict[str, dict[str, str]]:
    return json.loads(ICON_FILE.read_text())


def picture(filename: str, x: float, y: float, width: float, height: float) -> str:
    """Fill the box completely, cropping whatever does not fit."""
    return (
        f'<image href="{data_uri(filename)}" x="{x:.1f}" y="{y:.1f}" width="{width:.1f}" height="{height:.1f}" '
        f'preserveAspectRatio="xMidYMid slice"/>'
    )


def logo(name: str, x: float, y: float, size: float) -> str:
    entry = _icons()[name]
    return (
        f'<path transform="translate({x:.1f} {y:.1f}) scale({size / ICON_GRID:.4f})" '
        f'fill="{entry["color"]}" d="{entry["path"]}"/>'
    )
