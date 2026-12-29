# AI system inventory and risk register

**Organisation:** {{ORG_NAME}}  
**Date:** {{PACK_DATE}}  
**Owner:** AI governance lead / CISO  
**Machine-readable register:** `ai-risk-register.csv`

> Educational starter for AI inventory and risk tiering. Not legal advice. UK organisations should also consider UK GDPR, the Equality Act 2010, sector rules, and customer contracts.

---

## 1. Why keep this register

{{ORG_NAME}} needs a single inventory of AI systems, including shadow AI discovered in use. Each system is tiered using:

- **EU AI Act** risk tiers, used here as a practical classification reference even where the Act does not directly apply  
- **UK AI regulatory principles:** safety, security and robustness; appropriate transparency and explainability; fairness; accountability and governance; contestability and redress  
- **NIST AI RMF** functions: Govern, Map, Measure, Manage  

---

## 2. Risk tiering

### EU AI Act (reference)

| Tier | Meaning | Starter expectation |
| --- | --- | --- |
| Prohibited | Banned practices | Do not deploy |
| High-risk | Annex III / safety-component uses, including some employment and essential-service uses | DPIA, human oversight, logging, vendor evidence, executive approval |
| Limited risk | Transparency duties, e.g. chatbots and generative content | Tell people they are interacting with AI; label synthetic content where required |
| Minimal risk | Low impact tools | Inventory, acceptable use, basic security |
| GPAI / GPAI systemic | General-purpose models | Record provider, documentation, training-data and copyright posture |
| Out of scope | Not an AI system | Record why |

### UK principles (record all that are material)

Use the exact labels below in the CSV, separated by semicolons:

- Safety, security and robustness  
- Appropriate transparency and explainability  
- Fairness  
- Accountability and governance  
- Contestability and redress  

### NIST AI RMF

| Function | What to evidence |
| --- | --- |
| Govern | Policy, roles, accountability, supplier rules |
| Map | Context, intended use, affected people, data flows |
| Measure | Testing for bias, robustness, security, privacy leakage |
| Manage | Treatment, monitoring, incident response, human override |

---

## 3. Scoring

Likelihood and impact are combined into a 1–25 score (`inherent_risk_score` and `residual_risk_score`).

| Score | Band |
| --- | --- |
| 1–4 | Low |
| 5–9 | Medium |
| 10–16 | High |
| 17–25 | Critical |

High or critical residual risk needs a named owner, treatment plan and review date.

---

## 4. Required control themes

Every production or pilot system must describe:

| Theme | Example controls |
| --- | --- |
| Bias | Segment testing, Equality Act review, no fully automated reject for high-impact decisions |
| Hallucination | Human review, source citation, restricted use for legal/medical/financial advice |
| Prompt injection | Treat retrieved content as untrusted, tool allow-lists, no privileged actions without confirmation |
| Data leakage | Prompt filters, DLP, vendor training opt-out, no secrets or special category data in public tools |
| Human oversight | Named reviewer, ability to override, contestability route for affected people |

---

## 5. CSV fields

The register columns are:

`system_id`, `system_name`, `owner`, `business_purpose`, `vendor_or_inhouse`, `deployment_status`, `eu_ai_act_tier`, `uk_ai_principles`, `nist_ai_rmf_functions`, `inherent_risk_score`, `residual_risk_score`, `bias_controls`, `hallucination_controls`, `prompt_injection_controls`, `data_leakage_controls`, `human_oversight`, `last_reviewed`, `next_review`, `status`.

Validate with:

```bash
grckit validate templates/ai-governance/ai-risk-register.csv
```

---

## 6. Operating rhythm

| Activity | Frequency |
| --- | --- |
| Add a system before pilot or purchase | Before use |
| Review high-risk systems | Quarterly |
| Review other systems | On `next_review` (at least annually) |
| Reconcile with vendor assessments and DPIAs | Quarterly |
| Hunt for shadow AI (expense data, browser extensions, unsanctioned SaaS) | Quarterly |

Sample rows in the CSV are generic illustrations for {{ORG_NAME}}. Replace them before operational use.

---

*{{ORG_NAME}} · Starter AI risk register guide · Not legal advice · {{PACK_DATE}}*
