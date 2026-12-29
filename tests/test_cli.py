"""CLI command tests."""

from __future__ import annotations

from pathlib import Path

from typer.testing import CliRunner

from grckit.cli import app

runner = CliRunner()


def test_list_shows_frameworks_and_templates() -> None:
    result = runner.invoke(app, ["list"])
    assert result.exit_code == 0, result.output
    assert "UK GDPR" in result.output
    assert "ISO/IEC 27001:2022" in result.output
    assert "dpia-template.md" in result.output
    assert "ai-risk-register.csv" in result.output
    assert "iso27001-to-uk-gdpr-control-map.csv" in result.output


def test_init_scaffolds_pack(tmp_path: Path) -> None:
    out = tmp_path / "compliance-pack"
    result = runner.invoke(app, ["init", "--org", "Acme UK Ltd", "--out", str(out)])
    assert result.exit_code == 0, result.output
    dpia = (out / "uk-gdpr" / "dpia-template.md").read_text(encoding="utf-8")
    assert "Acme UK Ltd" in dpia
    assert "{{ORG_NAME}}" not in dpia
    ropa = (out / "uk-gdpr" / "ropa-template.csv").read_text(encoding="utf-8")
    assert "Acme UK Ltd" in ropa
    assert (out / "README.md").is_file()


def test_init_rejects_empty_org(tmp_path: Path) -> None:
    result = runner.invoke(app, ["init", "--org", "   ", "--out", str(tmp_path / "pack")])
    assert result.exit_code == 1


def test_validate_bundled_templates_pass() -> None:
    templates = Path(__file__).resolve().parents[1] / "templates"
    result = runner.invoke(app, ["validate", str(templates)])
    assert result.exit_code == 0, result.output
    assert "PASS" in result.output
    assert "ROPA" in result.output
    assert "AI Risk Register" in result.output
    assert "Vendor Risk Assessment" in result.output
    assert "Control Map" in result.output
    assert "Validation passed" in result.output


def test_validate_missing_path_exits_nonzero(tmp_path: Path) -> None:
    result = runner.invoke(app, ["validate", str(tmp_path / "missing.csv")])
    assert result.exit_code == 2


def test_validate_invalid_register_exits_nonzero(tmp_path: Path) -> None:
    bad = tmp_path / "ropa-template.csv"
    bad.write_text(
        "record_id,role,organisation,processing_activity,purpose,lawful_basis,"
        "special_category_condition,data_subjects,personal_data_categories,recipients,"
        "international_transfer,destination_country,transfer_mechanism,retention_period,"
        "security_measures,owner,last_reviewed,next_review,status\n"
        "ROPA-1,Controller,Acme UK Ltd,HR,Payroll,Not a basis,N/A,Employees,Pay,HMRC,"
        "No,N/A,N/A,6 years,MFA,,2026-01-01,2020-01-01,Active\n",
        encoding="utf-8",
    )
    result = runner.invoke(app, ["validate", str(bad)])
    assert result.exit_code == 1
    assert "FAIL" in result.output
    assert "lawful basis" in result.output.lower() or "Invalid lawful basis" in result.output


def test_coverage_prints_framework_statistics() -> None:
    result = runner.invoke(app, ["coverage"])
    assert result.exit_code == 0, result.output
    assert "ISO/IEC 27001:2022 Annex A" in result.output
    assert "93" in result.output
    assert "Cyber Essentials" in result.output
    assert "NIST AI RMF" in result.output
    assert "100.0%" in result.output
