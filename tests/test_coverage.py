"""Control coverage calculation tests."""

from __future__ import annotations

from pathlib import Path

from grckit.coverage import compute_coverage, extract_articles

TEMPLATES = Path(__file__).resolve().parents[1] / "templates"
MAPPING = TEMPLATES / "mappings" / "iso27001-to-uk-gdpr-control-map.csv"


def test_extract_articles() -> None:
    assert extract_articles("Art. 5; Art. 32; Art. 33") == ["5", "32", "33"]
    assert extract_articles("Article 28") == ["28"]


def test_bundled_mapping_covers_annex_a() -> None:
    report = compute_coverage(MAPPING)
    assert report.rows == 93
    assert report.iso_controls == 93
    assert report.iso_coverage_pct == 100.0
    assert report.iso_themes["Organisational"] == 37
    assert report.iso_themes["People"] == 8
    assert report.iso_themes["Physical"] == 14
    assert report.iso_themes["Technological"] == 34


def test_bundled_mapping_covers_cyber_essentials_and_nist() -> None:
    report = compute_coverage(MAPPING)
    assert report.cyber_coverage_pct == 100.0
    assert len(report.cyber_essentials_themes) == 5
    assert report.nist_coverage_pct == 100.0
    assert set(report.nist_ai_rmf_functions) == {"Govern", "Map", "Measure", "Manage"}


def test_bundled_mapping_includes_core_uk_gdpr_articles() -> None:
    report = compute_coverage(MAPPING)
    for article in ("5", "28", "30", "32", "33", "35"):
        assert article in report.uk_gdpr_articles


def test_coverage_counts_partial_map(tmp_path: Path) -> None:
    path = tmp_path / "map.csv"
    path.write_text(
        "iso27001_id,iso27001_name,iso27001_theme,uk_gdpr_articles,cyber_essentials,"
        "nist_ai_rmf,mapping_notes,owner,last_reviewed,next_review\n"
        "A.5.1,Policies,Organisational,Art. 5,N/A,Govern,Note,CISO,2026-11-15,2027-11-15\n"
        "A.8.5,Secure authentication,Technological,Art. 32,User access control,Manage,"
        "Note,CISO,2026-11-15,2027-11-15\n",
        encoding="utf-8",
    )
    report = compute_coverage(path)
    assert report.iso_controls == 2
    assert report.iso_coverage_pct == round(100.0 * 2 / 93, 1)
    assert report.cyber_essentials_themes == ["User access control"]
    assert set(report.nist_ai_rmf_functions) == {"Govern", "Manage"}
    assert report.unmapped_cyber == 1
