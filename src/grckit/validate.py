"""Validate kit CSV registers for schema, values, owners and review dates."""

from __future__ import annotations

import csv
from dataclasses import dataclass, field
from datetime import date, datetime
from pathlib import Path

from grckit.schemas import (
    CYBER_ESSENTIALS_THEMES,
    EU_AI_ACT_TIERS,
    ISO_THEMES,
    LAWFUL_BASES,
    NIST_AI_RMF_FUNCTIONS,
    REGISTER_STATUSES,
    ROPA_ROLES,
    SCHEMAS,
    TRANSFER_MECHANISMS,
    UK_AI_PRINCIPLES,
    YES_NO,
    YES_NO_NA,
    CsvSchema,
)


@dataclass
class Finding:
    """A single validation error or warning."""

    file: str
    row: int | None
    field: str
    message: str
    severity: str = "error"


@dataclass
class FileResult:
    """Validation outcome for one CSV file."""

    path: Path
    schema_name: str
    row_count: int
    findings: list[Finding] = field(default_factory=list)

    @property
    def error_count(self) -> int:
        return sum(1 for item in self.findings if item.severity == "error")

    @property
    def warning_count(self) -> int:
        return sum(1 for item in self.findings if item.severity == "warning")

    @property
    def ok(self) -> bool:
        return self.error_count == 0


def parse_iso_date(value: str) -> date | None:
    """Parse YYYY-MM-DD, returning None when the value is empty or invalid."""
    text = value.strip()
    if not text:
        return None
    try:
        return datetime.strptime(text, "%Y-%m-%d").date()
    except ValueError:
        return None


def split_multi(value: str) -> list[str]:
    """Split semicolon-separated multi-value fields."""
    return [part.strip() for part in value.split(";") if part.strip()]


def detect_schema(path: Path, headers: list[str]) -> CsvSchema | None:
    """Identify a schema from filename hints, then from required columns."""
    lowered_name = path.name.lower()
    header_set = {header.strip() for header in headers}

    for schema in SCHEMAS:
        if any(hint in lowered_name for hint in schema.filename_hints):
            return schema

    for schema in SCHEMAS:
        if set(schema.required_columns).issubset(header_set):
            return schema
    return None


def collect_csv_paths(target: Path) -> list[Path]:
    """Return CSV files to validate from a file or directory path."""
    resolved = target.expanduser().resolve()
    if not resolved.exists():
        raise FileNotFoundError(f"Path does not exist: {resolved}")
    if resolved.is_file():
        if resolved.suffix.lower() != ".csv":
            raise ValueError(f"Not a CSV file: {resolved}")
        return [resolved]
    return sorted(path for path in resolved.rglob("*.csv") if path.is_file())


def validate_path(target: Path, *, today: date | None = None) -> list[FileResult]:
    """Validate one CSV or every CSV under a directory."""
    as_of = today or date.today()
    results: list[FileResult] = []
    for csv_path in collect_csv_paths(target):
        results.append(validate_csv(csv_path, today=as_of))
    if not results:
        raise FileNotFoundError(f"No CSV registers found under {target}")
    return results


def validate_csv(path: Path, *, today: date | None = None) -> FileResult:
    """Validate a single CSV register."""
    as_of = today or date.today()
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        headers = list(reader.fieldnames or [])
        rows = list(reader)

    schema = detect_schema(path, headers)
    if schema is None:
        result = FileResult(path=path, schema_name="Unknown", row_count=len(rows))
        result.findings.append(
            Finding(
                file=path.name,
                row=None,
                field="schema",
                message="Could not match this CSV to a known kit register schema.",
            )
        )
        return result

    result = FileResult(path=path, schema_name=schema.name, row_count=len(rows))
    missing = [column for column in schema.required_columns if column not in headers]
    if missing:
        result.findings.append(
            Finding(
                file=path.name,
                row=None,
                field="columns",
                message=f"Missing required columns: {', '.join(missing)}",
            )
        )
        return result

    if not rows:
        result.findings.append(
            Finding(
                file=path.name,
                row=None,
                field="rows",
                message="Register contains no data rows.",
            )
        )
        return result

    for index, row in enumerate(rows, start=2):
        _validate_common(result, schema, row, index, as_of)
        if schema.name == "ROPA":
            _validate_ropa(result, row, index)
        elif schema.name == "AI Risk Register":
            _validate_ai_risk(result, row, index)
        elif schema.name == "Vendor Risk Assessment":
            _validate_vendor(result, row, index)
        elif schema.name == "Control Map":
            _validate_control_map(result, row, index)

    return result


def _cell(row: dict[str, str | None], column: str) -> str:
    value = row.get(column)
    return "" if value is None else str(value).strip()


def _add(
    result: FileResult,
    row: int | None,
    field_name: str,
    message: str,
    severity: str = "error",
) -> None:
    result.findings.append(
        Finding(
            file=result.path.name,
            row=row,
            field=field_name,
            message=message,
            severity=severity,
        )
    )


def _validate_common(
    result: FileResult,
    schema: CsvSchema,
    row: dict[str, str | None],
    index: int,
    today: date,
) -> None:
    owner = _cell(row, schema.owner_column)
    if not owner:
        _add(result, index, schema.owner_column, "Missing owner.")

    last_reviewed = _cell(row, "last_reviewed")
    next_review = _cell(row, schema.review_column)

    if last_reviewed and parse_iso_date(last_reviewed) is None:
        _add(result, index, "last_reviewed", "last_reviewed must use YYYY-MM-DD.")
    if not next_review:
        _add(result, index, schema.review_column, "Missing next review date.")
    else:
        parsed = parse_iso_date(next_review)
        if parsed is None:
            _add(result, index, schema.review_column, "next_review must use YYYY-MM-DD.")
        elif parsed < today:
            _add(
                result,
                index,
                schema.review_column,
                f"Review is overdue (next_review {parsed.isoformat()}).",
            )

    for column in schema.risk_columns:
        raw = _cell(row, column)
        if not raw:
            _add(result, index, column, f"Missing {column}.")
            continue
        try:
            score = int(raw)
        except ValueError:
            _add(result, index, column, f"{column} must be an integer from 1 to 25.")
            continue
        if score < 1 or score > 25:
            _add(result, index, column, f"{column} must be between 1 and 25.")

    if schema.lawful_basis_column:
        basis = _cell(row, schema.lawful_basis_column).lower()
        if not basis:
            _add(result, index, schema.lawful_basis_column, "Missing lawful basis.")
        elif basis not in LAWFUL_BASES:
            _add(
                result,
                index,
                schema.lawful_basis_column,
                f"Invalid lawful basis: {_cell(row, schema.lawful_basis_column)}",
            )

    status = _cell(row, "status")
    if "status" in schema.required_columns:
        if not status:
            _add(result, index, "status", "Missing status.")
        elif status.lower() not in REGISTER_STATUSES:
            _add(result, index, "status", f"Invalid status: {status}")


def _validate_ropa(result: FileResult, row: dict[str, str | None], index: int) -> None:
    role = _cell(row, "role").lower()
    if role not in ROPA_ROLES:
        _add(result, index, "role", "role must be Controller or Processor.")

    transfer = _cell(row, "international_transfer").lower()
    if transfer not in YES_NO:
        _add(result, index, "international_transfer", "international_transfer must be Yes or No.")

    mechanism = _cell(row, "transfer_mechanism").lower()
    if mechanism not in TRANSFER_MECHANISMS:
        _add(result, index, "transfer_mechanism", f"Invalid transfer mechanism: {mechanism}")
    elif transfer == "yes" and mechanism == "n/a":
        _add(
            result,
            index,
            "transfer_mechanism",
            "International transfers require a transfer mechanism other than N/A.",
        )
    elif transfer == "no" and mechanism not in {"n/a", ""}:
        _add(
            result,
            index,
            "transfer_mechanism",
            "transfer_mechanism should be N/A when international_transfer is No.",
            severity="warning",
        )

    if not _cell(row, "processing_activity"):
        _add(result, index, "processing_activity", "Missing processing activity.")
    if not _cell(row, "purpose"):
        _add(result, index, "purpose", "Missing purpose.")
    if not _cell(row, "retention_period"):
        _add(result, index, "retention_period", "Missing retention period.")


def _validate_ai_risk(result: FileResult, row: dict[str, str | None], index: int) -> None:
    tier = _cell(row, "eu_ai_act_tier").lower()
    if tier not in EU_AI_ACT_TIERS:
        _add(result, index, "eu_ai_act_tier", f"Invalid EU AI Act tier: {tier}")

    principles = split_multi(_cell(row, "uk_ai_principles"))
    if not principles:
        _add(result, index, "uk_ai_principles", "Missing UK AI principles.")
    else:
        unknown = [item for item in principles if item.lower() not in UK_AI_PRINCIPLES]
        if unknown:
            _add(
                result,
                index,
                "uk_ai_principles",
                f"Unknown UK AI principle(s): {', '.join(unknown)}",
            )

    functions = split_multi(_cell(row, "nist_ai_rmf_functions"))
    if not functions:
        _add(result, index, "nist_ai_rmf_functions", "Missing NIST AI RMF functions.")
    else:
        unknown_fn = [item for item in functions if item.lower() not in NIST_AI_RMF_FUNCTIONS]
        if unknown_fn:
            _add(
                result,
                index,
                "nist_ai_rmf_functions",
                f"Unknown NIST AI RMF function(s): {', '.join(unknown_fn)}",
            )

    for column in (
        "bias_controls",
        "hallucination_controls",
        "prompt_injection_controls",
        "data_leakage_controls",
        "human_oversight",
    ):
        if not _cell(row, column):
            _add(result, index, column, f"Missing {column.replace('_', ' ')}.")


def _validate_vendor(result: FileResult, row: dict[str, str | None], index: int) -> None:
    for column in (
        "processes_personal_data",
        "uk_gdpr_dpa_in_place",
        "international_transfer",
        "sla_reviewed",
    ):
        value = _cell(row, column).lower()
        if value not in YES_NO:
            _add(result, index, column, f"{column} must be Yes or No.")

    opt_out = _cell(row, "ai_training_opt_out").lower()
    if opt_out not in YES_NO_NA:
        _add(result, index, "ai_training_opt_out", "ai_training_opt_out must be Yes, No or N/A.")

    mechanism = _cell(row, "transfer_mechanism").lower()
    if mechanism not in TRANSFER_MECHANISMS:
        _add(result, index, "transfer_mechanism", f"Invalid transfer mechanism: {mechanism}")

    personal = _cell(row, "processes_personal_data").lower()
    dpa = _cell(row, "uk_gdpr_dpa_in_place").lower()
    if personal == "yes" and dpa != "yes":
        _add(
            result,
            index,
            "uk_gdpr_dpa_in_place",
            "Vendors that process personal data need a UK GDPR DPA in place.",
        )


def _validate_control_map(result: FileResult, row: dict[str, str | None], index: int) -> None:
    theme = _cell(row, "iso27001_theme").lower()
    if theme not in ISO_THEMES:
        _add(result, index, "iso27001_theme", f"Invalid ISO 27001 theme: {theme}")

    if not _cell(row, "iso27001_id"):
        _add(result, index, "iso27001_id", "Missing ISO 27001 control id.")
    if not _cell(row, "uk_gdpr_articles"):
        _add(result, index, "uk_gdpr_articles", "Missing UK GDPR article mapping.")

    for theme_name in split_multi(_cell(row, "cyber_essentials")):
        if theme_name.lower() not in CYBER_ESSENTIALS_THEMES:
            _add(
                result,
                index,
                "cyber_essentials",
                f"Unknown Cyber Essentials theme: {theme_name}",
            )

    nist_values = split_multi(_cell(row, "nist_ai_rmf"))
    if not nist_values:
        _add(result, index, "nist_ai_rmf", "Missing NIST AI RMF mapping.")
    for function in nist_values:
        if function.lower() not in NIST_AI_RMF_FUNCTIONS and function.lower() != "n/a":
            _add(result, index, "nist_ai_rmf", f"Unknown NIST AI RMF function: {function}")


def summarise(results: list[FileResult]) -> tuple[int, int]:
    """Return total error and warning counts."""
    errors = sum(item.error_count for item in results)
    warnings = sum(item.warning_count for item in results)
    return errors, warnings
