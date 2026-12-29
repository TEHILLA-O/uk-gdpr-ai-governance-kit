# Record of Processing Activities (ROPA)

**Organisation:** {{ORG_NAME}}  
**Date:** {{PACK_DATE}}  
**Owner:** DPO / privacy lead ({{DPO_EMAIL}})  
**Machine-readable register:** `ropa-template.csv`

> Educational starter aligned to UK GDPR Article 30 and ICO documentation guidance. Not legal advice.

UK GDPR Article 30 requires controllers and processors to keep a written record of processing. Organisations with fewer than 250 employees still need a ROPA if processing is not occasional, is likely to result in risk, or includes special category or criminal offence data. Most organisations that handle employee or customer data should keep a ROPA.

---

## 1. Organisation details (Article 30(1)(a) / 30(2)(a))

| Field | Entry |
| --- | --- |
| Controller / processor name | {{ORG_NAME}} |
| Contact | {{PRIVACY_EMAIL}} |
| DPO (if appointed) | {{DPO_EMAIL}} |
| UK representative (if required) | |
| EU representative (if required) | |
| Joint controllers (if any) | |

---

## 2. How to use the CSV register

The CSV contains both **controller** and **processor** rows, distinguished by the `role` column.

### Controller rows — Article 30(1)

Record at least:

- purposes of processing  
- categories of data subjects and personal data  
- categories of recipients, including recipients in third countries  
- restricted transfers and the safeguard (adequacy regulations, UK IDTA, UK Addendum to EU SCCs, BCRs, or an Article 49 derogation)  
- retention periods  
- general description of Article 32 security measures  
- lawful basis (needed for accountability even though Article 30 does not list it as a standalone field)

### Processor rows — Article 30(2)

Record at least:

- each controller on whose behalf you act  
- categories of processing carried out for that controller  
- restricted transfers and safeguards  
- Article 32 security measures  

Use `Processor - instructed by controller` as the lawful basis value on processor rows.

---

## 3. Lawful bases (UK GDPR Article 6)

| Basis | Typical use |
| --- | --- |
| Consent | Optional marketing where consent is freely given, specific, informed and withdrawable |
| Contract | Processing necessary to perform a contract with the individual |
| Legal obligation | Employment, tax, accounting, regulatory duties |
| Vital interests | Life-or-death situations |
| Public task | Public authorities exercising official functions |
| Legitimate interests | Necessary business interests balanced against individuals' rights |

Special category data also needs an Article 9 condition, recorded in `special_category_condition`.

---

## 4. International / restricted transfers

A transfer is restricted if personal data is sent outside the UK to a country without UK adequacy regulations, unless an exemption applies.

| Mechanism | When to record it |
| --- | --- |
| Adequacy regulations | Destination is covered by UK adequacy regulations |
| UK IDTA | International Data Transfer Agreement |
| UK Addendum to EU SCCs | UK Addendum used with EU standard contractual clauses |
| Binding corporate rules | Approved BCRs |
| Article 49 derogation | Exceptional, one-off transfers only — document the justification |
| N/A | No restricted transfer |

Complete a transfer risk assessment where the ICO expects one, and keep it with the ROPA.

---

## 5. Maintenance

| Activity | Frequency | Owner |
| --- | --- | --- |
| Add new processing before go-live | As needed | Processing owner |
| Review each row | At least annually, or on `next_review` | Processing owner |
| Reconcile with vendor list, DPIAs and AI inventory | Quarterly | DPO / privacy lead |
| Provide the ROPA to the ICO on request | On request | DPO / privacy lead |

Validate the CSV with:

```bash
grckit validate templates/uk-gdpr/ropa-template.csv
```

---

## 6. Sample activities in this starter register

The CSV includes generic examples for {{ORG_NAME}}:

- HR administration (controller, legal obligation)  
- Customer account management (controller, contract, UK IDTA)  
- Marketing (controller, consent)  
- Occupational health (controller, special category)  
- Hosted analytics (processor)  
- Client payroll processing (processor)  

Replace every sample row with the organisation's actual processing before operational use.

---

*{{ORG_NAME}} · Starter ROPA guide · Not legal advice · {{PACK_DATE}}*
