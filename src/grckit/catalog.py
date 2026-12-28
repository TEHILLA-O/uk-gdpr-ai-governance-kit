"""Catalogue of templates and frameworks shipped with the kit."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from grckit.paths import templates_root


@dataclass(frozen=True)
class TemplateEntry:
    """A single template file in the kit."""

    relative_path: str
    framework: str
    title: str
    kind: str


FRAMEWORKS: tuple[str, ...] = (
    "UK GDPR / DPA 2018",
    "ISO/IEC 27001:2022",
    "UK Cyber Essentials",
    "NIST AI RMF",
    "UK AI regulatory principles",
    "EU AI Act (risk tiering reference)",
)


TEMPLATES: tuple[TemplateEntry, ...] = (
    TemplateEntry(
        "uk-gdpr/dpia-template.md",
        "UK GDPR / DPA 2018",
        "Data Protection Impact Assessment (ICO-aligned)",
        "markdown",
    ),
    TemplateEntry(
        "uk-gdpr/ropa-template.csv",
        "UK GDPR / DPA 2018",
        "Article 30 Record of Processing Activities (CSV)",
        "csv",
    ),
    TemplateEntry(
        "uk-gdpr/ropa-template.md",
        "UK GDPR / DPA 2018",
        "Article 30 Record of Processing Activities (guide)",
        "markdown",
    ),
    TemplateEntry(
        "uk-gdpr/dsar-workflow-playbook.md",
        "UK GDPR / DPA 2018",
        "DSAR workflow playbook",
        "markdown",
    ),
    TemplateEntry(
        "uk-gdpr/data-breach-response-playbook.md",
        "UK GDPR / DPA 2018",
        "Personal data breach response playbook",
        "markdown",
    ),
    TemplateEntry(
        "ai-governance/ai-risk-register.csv",
        "NIST AI RMF",
        "AI system inventory and risk register (CSV)",
        "csv",
    ),
    TemplateEntry(
        "ai-governance/ai-risk-register.md",
        "NIST AI RMF",
        "AI system inventory and risk register (guide)",
        "markdown",
    ),
    TemplateEntry(
        "ai-governance/ai-acceptable-use-policy.md",
        "UK AI regulatory principles",
        "AI acceptable use and shadow-AI policy",
        "markdown",
    ),
    TemplateEntry(
        "vendor-risk/third-party-vendor-risk-assessment.csv",
        "ISO/IEC 27001:2022",
        "Third-party vendor risk assessment (CSV)",
        "csv",
    ),
    TemplateEntry(
        "vendor-risk/vendor-due-diligence-checklist.md",
        "UK GDPR / DPA 2018",
        "Vendor due diligence checklist",
        "markdown",
    ),
    TemplateEntry(
        "mappings/iso27001-to-uk-gdpr-control-map.csv",
        "ISO/IEC 27001:2022",
        "ISO 27001 to UK GDPR / Cyber Essentials / NIST AI RMF map",
        "csv",
    ),
    TemplateEntry(
        "mappings/control-mapping-guide.md",
        "ISO/IEC 27001:2022",
        "Control mapping guide",
        "markdown",
    ),
)


def iter_template_files(root: Path | None = None) -> list[Path]:
    """Return existing template files under the templates root."""
    base = root or templates_root()
    files: list[Path] = []
    for entry in TEMPLATES:
        path = base / entry.relative_path
        if path.is_file():
            files.append(path)
    return files
