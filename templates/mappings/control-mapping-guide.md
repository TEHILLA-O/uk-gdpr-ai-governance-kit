# Control mapping guide

**Organisation:** {{ORG_NAME}}  
**Date:** {{PACK_DATE}}  
**Owner:** CISO / DPO  
**Crosswalk:** `iso27001-to-uk-gdpr-control-map.csv`

> Educational starter crosswalk. Not legal advice and not a certification statement. ISO/IEC 27001, UK GDPR, Cyber Essentials and NIST AI RMF have different purposes; a mapping shows relationships, not equivalence.

---

## 1. What the crosswalk covers

The CSV maps every **ISO/IEC 27001:2022 Annex A** control (93 controls) to:

- relevant **UK GDPR** articles  
- a **UK Cyber Essentials** technical control theme, or `N/A`  
- one or more **NIST AI RMF** functions (`Govern`, `Map`, `Measure`, `Manage`)

Use it to avoid duplicate evidence collection. One access-review record can support ISO 27001 A.5.18, UK GDPR Articles 5 and 32, and Cyber Essentials user access control.

---

## 2. Framework snapshots

### ISO/IEC 27001:2022 Annex A

| Theme | Controls |
| --- | --- |
| Organisational (A.5) | 37 |
| People (A.6) | 8 |
| Physical (A.7) | 14 |
| Technological (A.8) | 34 |
| **Total** | **93** |

### UK GDPR (selected articles used in the map)

| Article | Topic |
| --- | --- |
| 5 | Principles |
| 6 | Lawful basis |
| 9 | Special category data |
| 17 | Erasure |
| 24 | Responsibility of the controller |
| 25 | Data protection by design and by default |
| 28 | Processor |
| 30 | Records of processing |
| 32 | Security of processing |
| 33 / 34 | Breach notification |
| 35 | DPIA |
| 37–39 | DPO |
| 44 / 46 | International transfers |

### UK Cyber Essentials (five technical controls)

1. Firewalls  
2. Secure configuration  
3. Security update management  
4. User access control  
5. Malware protection  

Not every ISO control maps to Cyber Essentials. Physical and privacy-specific controls are often `N/A` for Cyber Essentials even though they remain important for UK GDPR.

### NIST AI RMF

| Function | Use in this kit |
| --- | --- |
| Govern | Policies, roles, supplier and AI accountability |
| Map | Context, data flows, intended use, affected people |
| Measure | Testing, monitoring, independent review |
| Manage | Treatment, incident response, access, deletion, human override |

---

## 3. How to use the CSV

Required columns:

`iso27001_id`, `iso27001_name`, `iso27001_theme`, `uk_gdpr_articles`, `cyber_essentials`, `nist_ai_rmf`, `mapping_notes`, `owner`, `last_reviewed`, `next_review`

Multi-value cells use semicolons, for example `Art. 32; Art. 33`.

Validate and measure coverage:

```bash
grckit validate templates/mappings/iso27001-to-uk-gdpr-control-map.csv
grckit coverage
```

---

## 4. Evidence tips

| If you already have… | It can support… |
| --- | --- |
| ROPA | Article 30, A.5.9, A.5.33, A.5.34 |
| DPIA | Article 35, A.5.8, A.8.25 |
| DSAR playbook | Articles 12–15, A.5.37 |
| Breach playbook | Articles 33–34, A.5.24–A.5.28 |
| Vendor DPA file | Article 28, A.5.19–A.5.23 |
| AI risk register | NIST AI RMF, A.5.7, A.8.12, A.8.16 |
| Cyber Essentials certificate | Subset of A.8 technical controls |

---

## 5. Limitations

- Mapping notes are concise prompts, not a full Statement of Applicability.  
- UK GDPR compliance is outcome-based; implementing an ISO control does not by itself prove lawful processing.  
- Cyber Essentials is a UK government-backed baseline, not a substitute for Article 32.  
- NIST AI RMF is voluntary guidance; UK regulators may expect additional sector measures.  
- Re-validate mappings when standards or ICO guidance change.

---

*{{ORG_NAME}} · Starter control mapping guide · Not legal advice · {{PACK_DATE}}*
