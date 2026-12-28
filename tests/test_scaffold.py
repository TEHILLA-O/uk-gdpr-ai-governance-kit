"""Scaffolding and token replacement tests."""

from __future__ import annotations

from datetime import date
from pathlib import Path

import pytest

from grckit.catalog import TEMPLATES
from grckit.scaffold import apply_tokens, remaining_tokens, scaffold_pack, slugify_org


def test_slugify_org() -> None:
    assert slugify_org("Acme UK Ltd") == "acme-uk-ltd"


def test_apply_tokens_replaces_known_placeholders() -> None:
    text = "Welcome to {{ORG_NAME}} on {{PACK_DATE}}"
    result = apply_tokens(text, {"{{ORG_NAME}}": "Acme UK Ltd", "{{PACK_DATE}}": "2026-12-28"})
    assert result == "Welcome to Acme UK Ltd on 2026-12-28"
    assert remaining_tokens(result) == set()


def test_scaffold_replaces_tokens_in_every_template(tmp_path: Path) -> None:
    written = scaffold_pack(
        "Acme UK Ltd",
        tmp_path / "pack",
        pack_date=date(2026, 12, 28),
    )
    assert len(written) == len(TEMPLATES) + 1
    for path in written:
        content = path.read_text(encoding="utf-8")
        leftover = remaining_tokens(content)
        assert leftover == set(), f"{path} still contains {leftover}"
        if path.name != "README.md":
            assert "Acme UK Ltd" in content or path.suffix == ".csv"


def test_scaffold_refuses_nonempty_directory(tmp_path: Path) -> None:
    target = tmp_path / "pack"
    target.mkdir()
    (target / "existing.txt").write_text("keep", encoding="utf-8")
    with pytest.raises(FileExistsError):
        scaffold_pack("Acme UK Ltd", target)


def test_scaffold_force_overwrites(tmp_path: Path) -> None:
    target = tmp_path / "pack"
    target.mkdir()
    (target / "existing.txt").write_text("keep", encoding="utf-8")
    written = scaffold_pack("Acme UK Ltd", target, force=True)
    assert written
    assert (target / "uk-gdpr" / "dsar-workflow-playbook.md").is_file()


def test_scaffold_rejects_blank_org(tmp_path: Path) -> None:
    with pytest.raises(ValueError):
        scaffold_pack("  ", tmp_path / "pack")
