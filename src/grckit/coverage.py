"""Compute framework coverage statistics from the control mapping CSV."""

from __future__ import annotations

import csv
import re
from dataclasses import dataclass, field
from pathlib import Path

from grckit.paths import mapping_csv_path
from grckit.validate import split_multi

ISO_ANNEX_A_CONTROL_COUNT = 93
CYBER_ESSENTIALS_CONTROL_COUNT = 5
NIST_AI_RMF_FUNCTION_COUNT = 4

ARTICLE_PATTERN = re.compile(r"(?:Art(?:icle)?\.?\s*)?(\d+[A-Z]?)", re.IGNORECASE)


@dataclass
class CoverageReport:
    """Coverage statistics derived from the control mapping register."""

    source: Path
    iso_controls: int
    iso_expected: int = ISO_ANNEX_A_CONTROL_COUNT
    uk_gdpr_articles: list[str] = field(default_factory=list)
    cyber_essentials_themes: list[str] = field(default_factory=list)
    nist_ai_rmf_functions: list[str] = field(default_factory=list)
    iso_themes: dict[str, int] = field(default_factory=dict)
    unmapped_cyber: int = 0
    rows: int = 0

    @property
    def iso_coverage_pct(self) -> float:
        if self.iso_expected == 0:
            return 0.0
        return round(100.0 * self.iso_controls / self.iso_expected, 1)

    @property
    def cyber_coverage_pct(self) -> float:
        return round(
            100.0 * len(self.cyber_essentials_themes) / CYBER_ESSENTIALS_CONTROL_COUNT,
            1,
        )

    @property
    def nist_coverage_pct(self) -> float:
        return round(
            100.0 * len(self.nist_ai_rmf_functions) / NIST_AI_RMF_FUNCTION_COUNT,
            1,
        )


def extract_articles(value: str) -> list[str]:
    """Extract UK GDPR article identifiers from a mapping cell."""
    articles: list[str] = []
    for chunk in split_multi(value.replace(",", ";")):
        match = ARTICLE_PATTERN.search(chunk)
        if match:
            articles.append(match.group(1))
        elif chunk.strip():
            articles.append(chunk.strip())
    return articles


def compute_coverage(path: Path | None = None) -> CoverageReport:
    """Read the mapping CSV and compute coverage across the four frameworks."""
    source = path or mapping_csv_path()
    if not source.is_file():
        raise FileNotFoundError(f"Control mapping CSV not found: {source}")

    iso_ids: set[str] = set()
    articles: set[str] = set()
    cyber: set[str] = set()
    nist: set[str] = set()
    themes: dict[str, int] = {}
    unmapped_cyber = 0
    rows = 0

    with source.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            rows += 1
            control_id = (row.get("iso27001_id") or "").strip()
            if control_id:
                iso_ids.add(control_id)

            theme = (row.get("iso27001_theme") or "").strip()
            if theme:
                themes[theme] = themes.get(theme, 0) + 1

            for article in extract_articles(row.get("uk_gdpr_articles") or ""):
                articles.add(article)

            cyber_values = split_multi(row.get("cyber_essentials") or "")
            mapped_cyber = False
            for item in cyber_values:
                if item.lower() == "n/a":
                    continue
                cyber.add(item)
                mapped_cyber = True
            if not mapped_cyber:
                unmapped_cyber += 1

            for function in split_multi(row.get("nist_ai_rmf") or ""):
                if function.lower() != "n/a":
                    nist.add(function)

    def _article_key(value: str) -> tuple[int, str]:
        digits = "".join(ch for ch in value if ch.isdigit())
        return (int(digits) if digits else 0, value)

    return CoverageReport(
        source=source,
        iso_controls=len(iso_ids),
        uk_gdpr_articles=sorted(articles, key=_article_key),
        cyber_essentials_themes=sorted(cyber),
        nist_ai_rmf_functions=sorted(nist),
        iso_themes=dict(sorted(themes.items())),
        unmapped_cyber=unmapped_cyber,
        rows=rows,
    )
