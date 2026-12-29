"""CSV schemas and allowed values used by validation."""

from __future__ import annotations

from dataclasses import dataclass

LAWFUL_BASES: frozenset[str] = frozenset(
    {
        "consent",
        "contract",
        "legal obligation",
        "vital interests",
        "public task",
        "legitimate interests",
        "n/a",
        "processor - instructed by controller",
    }
)

SPECIAL_CATEGORY_CONDITIONS: frozenset[str] = frozenset(
    {
        "",
        "n/a",
        "explicit consent",
        "employment / social security / social protection",
        "vital interests",
        "not-for-profit body",
        "manifestly made public",
        "legal claims",
        "substantial public interest",
        "health or social care",
        "public health",
        "archiving / research / statistics",
    }
)

ROPA_ROLES: frozenset[str] = frozenset({"controller", "processor"})

YES_NO: frozenset[str] = frozenset({"yes", "no"})
YES_NO_NA: frozenset[str] = frozenset({"yes", "no", "n/a"})

TRANSFER_MECHANISMS: frozenset[str] = frozenset(
    {
        "n/a",
        "adequacy regulations",
        "uk idta",
        "uk addendum to eu sccs",
        "article 49 derogation",
        "binding corporate rules",
    }
)

EU_AI_ACT_TIERS: frozenset[str] = frozenset(
    {
        "prohibited",
        "high-risk",
        "limited risk",
        "minimal risk",
        "gpai",
        "gpai systemic",
        "out of scope",
    }
)

UK_AI_PRINCIPLES: frozenset[str] = frozenset(
    {
        "safety, security and robustness",
        "appropriate transparency and explainability",
        "fairness",
        "accountability and governance",
        "contestability and redress",
    }
)

NIST_AI_RMF_FUNCTIONS: frozenset[str] = frozenset({"govern", "map", "measure", "manage"})

CYBER_ESSENTIALS_THEMES: frozenset[str] = frozenset(
    {
        "firewalls",
        "secure configuration",
        "security update management",
        "user access control",
        "malware protection",
        "n/a",
    }
)

REGISTER_STATUSES: frozenset[str] = frozenset(
    {"draft", "active", "in review", "retired", "open", "closed"}
)

ISO_THEMES: frozenset[str] = frozenset({"organisational", "people", "physical", "technological"})


@dataclass(frozen=True)
class CsvSchema:
    """Validation schema for a kit CSV register."""

    name: str
    filename_hints: tuple[str, ...]
    required_columns: tuple[str, ...]
    owner_column: str
    review_column: str
    risk_columns: tuple[str, ...] = ()
    lawful_basis_column: str | None = None


ROPA_SCHEMA = CsvSchema(
    name="ROPA",
    filename_hints=("ropa",),
    required_columns=(
        "record_id",
        "role",
        "organisation",
        "processing_activity",
        "purpose",
        "lawful_basis",
        "special_category_condition",
        "data_subjects",
        "personal_data_categories",
        "recipients",
        "international_transfer",
        "destination_country",
        "transfer_mechanism",
        "retention_period",
        "security_measures",
        "owner",
        "last_reviewed",
        "next_review",
        "status",
    ),
    owner_column="owner",
    review_column="next_review",
    lawful_basis_column="lawful_basis",
)

AI_RISK_SCHEMA = CsvSchema(
    name="AI Risk Register",
    filename_hints=("ai-risk-register", "ai_risk"),
    required_columns=(
        "system_id",
        "system_name",
        "owner",
        "business_purpose",
        "vendor_or_inhouse",
        "deployment_status",
        "eu_ai_act_tier",
        "uk_ai_principles",
        "nist_ai_rmf_functions",
        "inherent_risk_score",
        "residual_risk_score",
        "bias_controls",
        "hallucination_controls",
        "prompt_injection_controls",
        "data_leakage_controls",
        "human_oversight",
        "last_reviewed",
        "next_review",
        "status",
    ),
    owner_column="owner",
    review_column="next_review",
    risk_columns=("inherent_risk_score", "residual_risk_score"),
)

VENDOR_SCHEMA = CsvSchema(
    name="Vendor Risk Assessment",
    filename_hints=("vendor-risk", "vendor_risk", "third-party-vendor"),
    required_columns=(
        "vendor_id",
        "vendor_name",
        "service_description",
        "data_processed",
        "processes_personal_data",
        "sub_processors",
        "uk_gdpr_dpa_in_place",
        "international_transfer",
        "transfer_mechanism",
        "ai_training_opt_out",
        "security_certifications",
        "sla_reviewed",
        "inherent_risk_score",
        "residual_risk_score",
        "owner",
        "last_reviewed",
        "next_review",
        "status",
    ),
    owner_column="owner",
    review_column="next_review",
    risk_columns=("inherent_risk_score", "residual_risk_score"),
)

CONTROL_MAP_SCHEMA = CsvSchema(
    name="Control Map",
    filename_hints=("control-map", "iso27001-to-uk-gdpr"),
    required_columns=(
        "iso27001_id",
        "iso27001_name",
        "iso27001_theme",
        "uk_gdpr_articles",
        "cyber_essentials",
        "nist_ai_rmf",
        "mapping_notes",
        "owner",
        "last_reviewed",
        "next_review",
    ),
    owner_column="owner",
    review_column="next_review",
)

SCHEMAS: tuple[CsvSchema, ...] = (
    ROPA_SCHEMA,
    AI_RISK_SCHEMA,
    VENDOR_SCHEMA,
    CONTROL_MAP_SCHEMA,
)
