"""Command line entry point: python -m mythlings ..."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import __version__
from .catalog import CATALOG, RARITY_MAX, STAT_NAMES, get
from .codex import DOCS, build_codex
from .forge import forge, install_art
from .render import ART_DIR, ROOT, render_cards, render_gallery_art


def _row(m):
    stars = "✦" * m.rarity + "·" * (RARITY_MAX - m.rarity)
    return f"{m.number}  {m.name_cn:<7} {m.name_en:<18} {stars:<5}  {m.temper} · {m.element}"


def cmd_list(args):
    print("MYTHLINGS · 小神话夜行图鉴 · VOL.01")
    print("-" * 74)
    for m in CATALOG:
        print(_row(m))
    print("-" * 74)
    print(f"{len(CATALOG)} keepers. 用 `mythlings show <编号或 id>` 翻开其中一只。")
    return 0


def cmd_show(args):
    try:
        m = get(args.key)
    except KeyError as exc:
        print(exc, file=sys.stderr)
        return 2
    print(f"No.{m.number}  {m.name_cn}  /  {m.name_en}")
    print(f"「{m.title}」 · {m.temper} · {m.element}系 · 稀有度 {m.rarity}{'✦' * m.rarity}{'✧' * (RARITY_MAX - m.rarity)}")
    print(f"\n“{m.quote}”\n\n{m.lore}")
    print(f"\n小小魔法 · {m.ability_name}：{m.ability}")
    print("  " + "  ".join(f"{k} {m.stats[k]}" for k in STAT_NAMES))
    print(f"栖息地：{m.habitat}    出没：{m.active_at}")
    print(f"身长：{m.size}    口粮：{m.diet}")
    print(f"饲养员悄悄话：{m.keeper_note}")
    return 0


def cmd_build(args):
    out = Path(args.out) if args.out else DOCS
    html = build_codex(out_dir=out)
    print(f"codex built: {html} ({html.stat().st_size:,} bytes)")
    if not args.out:
        print(f"cards built in: {out / 'cards'}")
    return 0


def cmd_forge(args):
    raw = Path(args.out) if args.out else ROOT / "build" / "raw"
    forge(raw, look=args.look, gif_scale=args.gif_scale)
    if args.install:
        written = install_art(raw, ART_DIR)
        print(f"installed {len(written)} GIFs into {ART_DIR}")
        print("Re-run `python -m mythlings build` to repaint cards and the codex.")
    else:
        print(f"raw sprites forged into {raw}")
        print(f"Add --install to copy them into {ART_DIR}")
    return 0


def cmd_art(args):
    paths = render_cards(out_dir=ROOT / "docs" / "cards")
    paths += render_gallery_art(out_dir=ROOT / "docs")
    for p in paths:
        print(p)
    return 0


def build_parser():
    p = argparse.ArgumentParser(prog="mythlings", description="MYTHLINGS · 小神话夜行图鉴：像素小精灵的原创图鉴、收藏卡与离线互动展台。")
    p.add_argument("--version", action="version", version=f"mythlings {__version__}")
    sub = p.add_subparsers(dest="command")
    q = sub.add_parser("list", help="列出七只小神话")
    q.set_defaults(func=cmd_list)
    q = sub.add_parser("show", help="查看一只小神话的完整档案")
    q.add_argument("key", help="三位编号或 id，例如 004 / yawnveil")
    q.set_defaults(func=cmd_show)
    q = sub.add_parser("build", help="重绘收藏卡并生成 docs/index.html 单文件图鉴")
    q.add_argument("--out", help="输出目录（默认仓库的 docs/）")
    q.set_defaults(func=cmd_build)
    q = sub.add_parser("forge", help="调用随仓库附带的像素引擎重新生成 GIF")
    q.add_argument("--out", help="原始 sprite 输出目录（默认 build/raw）")
    q.add_argument("--look", choices=["vivid", "classic"], default="vivid")
    q.add_argument("--gif-scale", type=int, default=8)
    q.add_argument("--install", action="store_true", help="把生成的 GIF 覆盖到 mythlings/art/")
    q.set_defaults(func=cmd_forge)
    q = sub.add_parser("art", help="只重绘 docs/cards 与 docs/banner.png")
    q.set_defaults(func=cmd_art)
    return p


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if not getattr(args, "func", None):
        parser.print_help()
        return 0
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
