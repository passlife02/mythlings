"""MYTHLINGS — a tiny field codex of original pixel familiars."""

__version__ = "1.0.0"

from .catalog import CATALOG, STAT_NAMES, Mythling, get

__all__ = ["CATALOG", "STAT_NAMES", "Mythling", "get", "__version__"]
