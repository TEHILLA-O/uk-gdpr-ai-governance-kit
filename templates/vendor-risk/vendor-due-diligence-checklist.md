# Vendor due diligence checklist

**Organisation:** {{ORG_NAME}}  
**Date:** {{PACK_DATE}}  
**Owner:** Procurement with CISO and DPO  
**Register:** `third-party-vendor-risk-assessment.csv`

> Educational starter for third-party security, privacy and AI checks. Not legal advice.

Complete this checklist before contract signature and at each `next_review` date. Record the outcome on the vendor risk CSV.

---

## 1. Intake

| Field | Entry |
| --- | --- |
| Vendor legal name | |
| Service | |
| Business owner | |
| Will the vendor process personal data? | Yes / No |
| Will the vendor use AI or sub-processors that use AI? | Yes / No |
| Data locations | |
| Contract start / renewal | |

If the vendor will **not** process personal data and has no access to {{ORG_NAME}} systems, complete sections 2 and 7 only, unless security requires more.

---

## 2. Security

- [ ] Security questionnaire completed  
- [ ] Independent assurance reviewed (ISO/IEC 27001, Cyber Essentials / Plus, SOC 2, or equivalent)  
- [ ] Scope of certification covers the service being bought  
- [ ] Encryption in transit and at rest  
- [ ] MFA and least-privilege administration  
- [ ] Vulnerability and patch management  
- [ ] Logging, monitoring and incident notification timelines  
- [ ] Backup, resilience and deletion on exit  
- [ ] Penetration test summary available under NDA where risk is high  
- [ ] Secure development if the vendor builds software for {{ORG_NAME}}  

---

## 3. UK GDPR processor terms (Article 28)

Required if the vendor processes personal data on behalf of {{ORG_NAME}}:

- [ ] Written contract / DPA in place **before** processing starts  
- [ ] Documented instructions only  
- [ ] Confidentiality commitments  
- [ ] Article 32 security measures  
- [ ] Sub-processor authorisation and flow-down terms  
- [ ] Assistance with DSARs, DPIAs and breaches  
- [ ] Breach notice without undue delay  
- [ ] Deletion or return at end of contract  
- [ ] Audit / information rights  
- [ ] International transfer terms if data leaves the UK  

If {{ORG_NAME}} is itself a processor, confirm the controller has authorised the sub-processor.

---

## 4. Sub-processors and supply chain

- [ ] Current sub-processor list obtained  
- [ ] Locations recorded  
- [ ] Right to object to new sub-processors  
- [ ] Material fourth parties identified for high-risk services  
- [ ] Continuity if a sub-processor fails  

---

## 5. International / restricted transfers

- [ ] Confirm whether personal data is accessed from or stored outside the UK  
- [ ] Record the mechanism: adequacy regulations, UK IDTA, UK Addendum to EU SCCs, BCRs, or Article 49 derogation  
- [ ] Transfer risk assessment completed where required  
- [ ] Onward transfers by sub-processors covered  

---

## 6. AI and model training

Complete if the service includes AI or may use customer data to improve models:

- [ ] Confirm whether prompts, files or outputs are used for training  
- [ ] Contractual **training opt-out** or zero-retention setting enabled  
- [ ] Human review settings understood  
- [ ] Data residency of inference and logging  
- [ ] Prompt / output retention period  
- [ ] Ability to delete tenant data from logs and fine-tunes  
- [ ] Provider acceptable-use and copyright terms reviewed  
- [ ] AI risk register entry created  
- [ ] DPIA considered if personal data or high-impact decisions are involved  

---

## 7. Commercial and SLA

- [ ] Availability and support hours  
- [ ] Incident notification SLA (privacy incidents should be measured in hours, not days)  
- [ ] Service credits vs actual business impact  
- [ ] Exit assistance and data export format  
- [ ] Insurance  
- [ ] Right to terminate for material security or privacy breach  

---

## 8. Risk scoring and decision

Score inherent and residual risk from 1 to 25 on the vendor CSV.

| Decision | Criteria |
| --- | --- |
| Approve | Residual risk acceptable; DPA and security evidence complete |
| Approve with conditions | Named actions and dates on the CSV / contract |
| Reject | Unmitigated high risk, missing Article 28 terms, or training use of personal data without a lawful, approved basis |

| Role | Name | Decision | Date |
| --- | --- | --- | --- |
| Business owner | | | |
| Security | | | |
| Privacy / DPO | | | |
| Procurement | | | |

---

## 9. Ongoing monitoring

- Review high-risk vendors at least annually, sooner after incidents or ownership change  
- Re-check certifications before expiry  
- Re-validate AI training settings after product changes  
- Update the ROPA if recipients or transfer mechanisms change  

Validate the CSV with:

```bash
grckit validate templates/vendor-risk/third-party-vendor-risk-assessment.csv
```

---

*{{ORG_NAME}} · Starter vendor due diligence checklist · Not legal advice · {{PACK_DATE}}*
