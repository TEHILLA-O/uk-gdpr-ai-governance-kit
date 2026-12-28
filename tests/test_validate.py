"""CSV schema validation tests."""

from __future__ import annotations

from datetime import date
from pathlib import Path

from grckit.validate import detect_schema, parse_iso_date, validate_csv, validate_path

TODAY = date(2026, 12, 28)
TEMPLATES = Path(__file__).resolve().parents[1] / "templates"


def test_parse_iso_date() -> None:
    assert parse_iso_date("2026-12-28") == date(2026, 12, 28)
    assert parse_iso_date("28/12/2026") is None
    assert parse_iso_date("") is None


def test_bundled_ropa_is_valid() -> None:
    result = validate_csv(TEMPLATES / "uk-gdpr" / "ropa-template.csv", today=TODAY)
    assert result.ok, result.findings
    assert result.schema_name == "ROPA"
    assert result.row_count >= 4


def test_bundled_ai_register_is_valid() -> None:
    result = validate_csv(TEMPLATES / "ai-governance" / "ai-risk-register.csv", today=TODAY)
    assert result.ok, result.findings
    assert result.schema_name == "AI Risk Register"


def test_bundled_vendor_register_is_valid() -> None:
    result = validate_csv(
        TEMPLATES / "vendor-risk" / "third-party-vendor-risk-assessment.csv",
        today=TODAY,
    )
    assert result.ok, result.findings
    assert result.schema_name == "Vendor Risk Assessment"


def test_bundled_control_map_is_valid() -> None:
    result = validate_csv(
        TEMPLATES / "mappings" / "iso27001-to-uk-gdpr-control-map.csv",
        today=TODAY,
    )
    assert result.ok, result.findings
    assert result.row_count == 93


def test_validate_directory_finds_all_registers() -> None:
    results = validate_path(TEMPLATES, today=TODAY)
    names = {item.schema_name for item in results}
    assert names == {"ROPA", "AI Risk Register", "Vendor Risk Assessment", "Control Map"}
    assert all(item.ok for item in results)


def test_missing_required_column_is_an_error(tmp_path: Path) -> None:
    path = tmp_path / "ropa.csv"
    path.write_text("record_id,role,owner\nROPA-1,Controller,DPO\n", encoding="utf-8")
    result = validate_csv(path, today=TODAY)
    assert not result.ok
    assert any("Missing required columns" in finding.message for finding in result.findings)


def test_invalid_lawful_basis_missing_owner_and_overdue_review(tmp_path: Path) -> None:
    path = tmp_path / "ropa-template.csv"
    path.write_text(
        "record_id,role,organisation,processing_activity,purpose,lawful_basis,"
        "special_category_condition,data_subjects,personal_data_categories,recipients,"
        "international_transfer,destination_country,transfer_mechanism,retention_period,"
        "security_measures,owner,last_reviewed,next_review,status\n"
        "ROPA-1,Controller,Acme UK Ltd,HR,Payroll,Because we want to,N/A,Employees,Pay,"
        "HMRC,No,N/A,N/A,6 years,MFA,,2026-01-01,2025-01-01,Active\n",
        encoding="utf-8",
    )
    result = validate_csv(path, today=TODAY)
    messages = " ".join(finding.message for finding in result.findings)
    assert not result.ok
    assert "Invalid lawful basis" in messages
    assert "Missing owner" in messages
    assert "overdue" in messages


def test_invalid_risk_score(tmp_path: Path) -> None:
    path = tmp_path / "ai-risk-register.csv"
    path.write_text(
        "system_id,system_name,owner,business_purpose,vendor_or_inhouse,deployment_status,"
        "eu_ai_act_tier,uk_ai_principles,nist_ai_rmf_functions,inherent_risk_score,"
        "residual_risk_score,bias_controls,hallucination_controls,prompt_injection_controls,"
        "data_leakage_controls,human_oversight,last_reviewed,next_review,status\n"
        "AI-9,Test,CISO,Testing,Vendor,Pilot,Limited risk,Fairness,Govern,99,4,"
        "Bias tests,Human review,Allow-list tools,No personal data,Human approves,"
        "2026-11-15,2027-11-15,Active\n",
        encoding="utf-8",
    )
    result = validate_csv(path, today=TODAY)
    assert not result.ok
    assert any("between 1 and 25" in finding.message for finding in result.findings)


def test_vendor_personal_data_requires_dpa(tmp_path: Path) -> None:
    path = tmp_path / "third-party-vendor-risk-assessment.csv"
    path.write_text(
        "vendor_id,vendor_name,service_description,data_processed,processes_personal_data,"
        "sub_processors,uk_gdpr_dpa_in_place,international_transfer,transfer_mechanism,"
        "ai_training_opt_out,security_certifications,sla_reviewed,inherent_risk_score,"
        "residual_risk_score,owner,last_reviewed,next_review,status\n"
        "VEN-9,Example SaaS Ltd,CRM,Customer emails,Yes,None,No,No,N/A,N/A,ISO 27001,Yes,"
        "10,8,CISO,2026-11-15,2027-11-15,Active\n",
        encoding="utf-8",
    )
    result = validate_csv(path, today=TODAY)
    assert not result.ok
    assert any("UK GDPR DPA" in finding.message for finding in result.findings)


def test_detect_schema_from_filename() -> None:
    schema = detect_schema(Path("ropa-template.csv"), ["unrelated"])
    assert schema is not None
    assert schema.name == "ROPA"
