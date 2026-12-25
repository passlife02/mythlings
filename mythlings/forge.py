"""Regenerate the animated sprites with the vendored pixel-art engine."""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

from .catalog import CATALOG
from .render import ROOT


def forge(out_dir: Path, look: str = "vivid", gif_scale: int = 8) -> Path:
    """Run the upstream generator for the seven base creatures.

    Returns the folder containing the raw generator output. The upstream
    command is a normal Python subprocess; no network access is involved.
    """
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    slugs = sorted({m.base for m in CATALOG})
    entry = ROOT / "generate_assets.py"
    launcher = [sys.executable, str(entry)] if entry.exists() else [sys.executable, "-m", "generate_assets"]
    cmd = launcher + [
        "--only", "enemies", "--types", ",".join(slugs),
        "--look", look, "--gif", "--gif-scale", str(gif_scale),
        "--scales", "1,4,8", "--no-atlas", "--output", str(out_dir),
    ]
    subprocess.run(cmd, cwd=str(ROOT), check=True)
    return out_dir


def install_art(raw_dir: Path, art_dir: Path) -> list[Path]:
    """Copy the freshly forged GIFs into the package under editorial ids."""
    raw = Path(raw_dir) / "characters" / "enemies"
    art_dir = Path(art_dir)
    art_dir.mkdir(parents=True, exist_ok=True)
    written = []
    for m in CATALOG:
        target = art_dir / f"{m.id}.gif"
        shutil.copyfile(raw / f"{m.sprite}_8x.gif", target)
        written.append(target)
    return written
