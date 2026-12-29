"""Shared fixtures for grckit tests."""

from __future__ import annotations

from datetime import date
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = REPO_ROOT / "templates"
FROZEN_TODAY = date(2026, 12, 28)


@pytest.fixture
def templates_dir() -> Path:
    return TEMPLATES


@pytest.fixture
def frozen_today() -> date:
    return FROZEN_TODAY
