"""Build the single-file, offline-playable MYTHLINGS field codex."""

from __future__ import annotations

import base64
import json
from pathlib import Path

from .catalog import CATALOG
from .render import ART_DIR, ROOT, render_cards, render_gallery_art

TEMPLATE = Path(__file__).with_name("codex_template.html")
DOCS = ROOT / "docs"


def _data_uri(path: Path, mime: str) -> str:
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def build_codex(out_dir: Path = DOCS, art_dir: Path = ART_DIR, catalog=CATALOG) -> Path:
    """Render cards + editorial art, then write docs/index.html.

    The HTML embeds every animated GIF and every final collector card as a data
    URI, so the page is one portable file with zero runtime network calls.
    """
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    cards_dir = out_dir / "cards"
    render_cards(catalog, Path(art_dir), cards_dir)
    render_gallery_art(Path(art_dir), out_dir)

    art_json = {m.id: _data_uri(Path(art_dir) / f"{m.id}.gif", "image/gif") for m in catalog}
    card_json = {m.id: _data_uri(cards_dir / f"{m.number}_{m.id}.png", "image/png") for m in catalog}
    catalog_json = [m.as_dict() for m in catalog]

    html = TEMPLATE.read_text(encoding="utf-8")
    html = html.replace("__CATALOG__", json.dumps(catalog_json, ensure_ascii=False))
    html = html.replace("__ART_JSON__", json.dumps(art_json, ensure_ascii=False))
    html = html.replace("__CARD_JSON__", json.dumps(card_json, ensure_ascii=False))
    html = html.replace("__SHOWCASE_CARD__", card_json["honeystone"])
    target = out_dir / "index.html"
    target.write_text(html, encoding="utf-8", newline="\n")
    return target


if __name__ == "__main__":
    print(build_codex())
