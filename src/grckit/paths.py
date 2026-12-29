"""Locate bundled templates in editable installs and packaged wheels."""

from __future__ import annotations

from pathlib import Path


def templates_root() -> Path:
    """Return the directory that contains the kit templates."""
    packaged = Path(__file__).resolve().parent / "templates"
    if packaged.is_dir():
        return packaged

    repo_root = Path(__file__).resolve().parents[2] / "templates"
    if repo_root.is_dir():
        return repo_root

    raise FileNotFoundError(
        "Could not locate kit templates. Reinstall grckit or run from a source checkout."
    )


def mapping_csv_path() -> Path:
    """Return the ISO 27001 crosswalk CSV shipped with the kit."""
    return templates_root() / "mappings" / "iso27001-to-uk-gdpr-control-map.csv"
