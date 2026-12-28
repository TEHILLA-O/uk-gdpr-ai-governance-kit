# UK GDPR, ISO 27001 & AI Governance Starter Kit

Open-source starter templates and a Python CLI for UK GDPR accountability, ISO/IEC 27001 control mapping, vendor risk, and practical AI governance.

The kit is aimed at UK organisations that need a clean first pack: DPIA, ROPA, DSAR and breach playbooks, an AI risk register, vendor due diligence, and a crosswalk from ISO 27001:2022 Annex A to UK GDPR, Cyber Essentials, and NIST AI RMF.

**These materials are educational starter documents, not legal advice.** They do not create a solicitor-client relationship and they are not a substitute for advice from a qualified practitioner, your DPO, or the ICO.

## Quickstart

```bash
python -m pip install -e ".[dev]"

grckit list
grckit init --org "Acme UK Ltd" --out ./compliance-pack
grckit validate ./compliance-pack
grckit coverage
```

Python 3.11 or later is required.

## What you get

| Area | Files |
| --- | --- |
| UK GDPR | DPIA, ROPA (CSV + guide), DSAR playbook, breach playbook |
| AI governance | AI risk register (CSV + guide), acceptable use / shadow-AI policy |
| Vendor risk | Vendor assessment CSV, due diligence checklist |
| Mappings | ISO 27001:2022 Annex A crosswalk to UK GDPR, Cyber Essentials, NIST AI RMF |

Placeholder tokens such as `{{ORG_NAME}}` are replaced by `grckit init`. Sample registers use generic organisations and roles only.

## Directory map

```text
.
├── templates/
│   ├── uk-gdpr/
│   │   ├── dpia-template.md
│   │   ├── ropa-template.csv
│   │   ├── ropa-template.md
│   │   ├── dsar-workflow-playbook.md
│   │   └── data-breach-response-playbook.md
│   ├── ai-governance/
│   │   ├── ai-risk-register.csv
│   │   ├── ai-risk-register.md
│   │   └── ai-acceptable-use-policy.md
│   ├── vendor-risk/
│   │   ├── third-party-vendor-risk-assessment.csv
│   │   └── vendor-due-diligence-checklist.md
│   └── mappings/
│       ├── iso27001-to-uk-gdpr-control-map.csv
│       └── control-mapping-guide.md
├── src/grckit/          # CLI package
├── tests/               # pytest suite
├── pyproject.toml
└── README.md
```

## CLI

### `grckit list`

Lists frameworks covered by the kit and every template path.

### `grckit init --org "Acme UK Ltd" --out ./compliance-pack`

Copies the templates into a new directory and replaces organisation tokens. Use `--force` to overwrite a non-empty output directory.

### `grckit validate <path>`

Validates one CSV register or every CSV under a directory. Checks include:

- required columns
- lawful bases (ROPA)
- risk scores in the range 1–25
- missing owners
- overdue `next_review` dates
- transfer mechanisms, AI tiers, and vendor DPA flags

The command prints a Rich summary table and exits non-zero when errors are found.

### `grckit coverage`

Reads the ISO 27001 mapping CSV and prints coverage statistics for Annex A, UK GDPR articles, Cyber Essentials themes, and NIST AI RMF functions.

## Frameworks referenced

- UK GDPR and the Data Protection Act 2018
- ICO accountability guidance (DPIA, ROPA, DSAR, breach notification)
- ISO/IEC 27001:2022 Annex A
- UK Cyber Essentials (five technical controls)
- NIST AI Risk Management Framework
- UK government AI regulatory principles
- EU AI Act risk tiers, used as a classification reference

## Development

```bash
python -m pip install -e ".[dev]"
ruff check .
ruff format --check .
pytest
```

CI runs the same lint and test commands on Python 3.11, 3.12 and 3.13.

## Licence

MIT. See [LICENSE](LICENSE).

## Disclaimer

This repository provides starter GRC and AI governance materials for learning and internal drafting. Laws, regulatory guidance, and certification schemes change. Validate every template against your processing, contracts, and professional advice before operational use. Nothing in this kit is legal advice.
