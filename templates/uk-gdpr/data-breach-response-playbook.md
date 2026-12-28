# Personal data breach response playbook

**Organisation:** {{ORG_NAME}}  
**Date:** {{PACK_DATE}}  
**Owner:** CISO with DPO / privacy lead  
**Security contact:** {{SECURITY_EMAIL}}  
**Privacy contact:** {{PRIVACY_EMAIL}} / {{DPO_EMAIL}}

> Educational starter aligned to UK GDPR Articles 33 and 34 and ICO breach guidance. Not legal advice. The 72-hour ICO clock starts when {{ORG_NAME}} becomes **aware** of a personal data breach.

---

## 1. What is a personal data breach?

A breach of security leading to accidental or unlawful destruction, loss, alteration, unauthorised disclosure of, or access to, personal data. Examples: misdirected email, lost unencrypted laptop, ransomware, processor incident, AI tool leaking prompt data, stolen credentials.

A near miss or a confidentiality incident that does **not** involve personal data is still logged, but it is not an Article 33 breach.

---

## 2. Roles

| Role | Responsibility |
| --- | --- |
| Incident lead (CISO or deputy) | Containment, evidence, technical recovery |
| DPO / privacy lead | Breach assessment, ICO decision, individual notification |
| Business owner | Customer / staff communications support |
| Processor manager | Coordinate processor notifications and assistance |
| Executive sponsor | High-severity decisions and external statements |

Processors must notify the controller **without undue delay** after becoming aware of a breach.

---

## 3. 72-hour timeline

| When | Action |
| --- | --- |
| Hour 0 | Awareness. Open the breach log. Start containment. |
| Hours 0–4 | Convene incident team. Preserve evidence. Identify personal data involved. |
| Hours 4–24 | Assess risk to individuals. Decide if the ICO must be notified. |
| Hours 24–48 | Draft ICO notification if required. Decide whether individuals must be told. |
| By hour 72 | Notify the ICO unless the breach is unlikely to result in a risk to individuals. If delayed, document reasons. |
| After 72 hours | Complete remaining investigation, notify individuals without undue delay if required, close lessons learned. |

If {{ORG_NAME}} is a processor, notify the controller immediately; the controller owns the ICO decision unless the contract says otherwise.

---

## 4. Severity matrix

Score **likelihood of harm** and **severity of harm** from 1 to 5. Score = likelihood × severity.

| Score | Band | Typical ICO position | Typical individual notice |
| --- | --- | --- | --- |
| 1–4 | Low | Unlikely to need ICO notification if no risk | Usually not required |
| 5–9 | Medium | Assess carefully; notify if any risk remains | Consider, especially if special category data |
| 10–16 | High | Notify ICO | Notify individuals unless an Article 34 exception applies |
| 17–25 | Critical | Notify ICO immediately | Notify individuals without undue delay; consider wider communications |

Factors that increase severity: special category data, financial data, children, identity documents, large volume, vulnerable people, malicious intent, unencrypted data, inability to contain.

Article 34 exceptions (narrow): data were encrypted / unintelligible; subsequent measures ensure high risk is no longer likely; individual notice would involve disproportionate effort (then use a public communication).

---

## 5. Containment checklist

- [ ] Isolate affected accounts, devices, mailboxes or AI tools  
- [ ] Reset credentials and revoke tokens  
- [ ] Stop further sharing or publication  
- [ ] Ask recipients of misdirected data to delete it and confirm  
- [ ] Engage processors and obtain their incident report  
- [ ] Preserve logs, emails and forensic images  
- [ ] Check backups and ransomware scope  
- [ ] Consider whether law enforcement should be contacted  
- [ ] Record every action with timestamps  

---

## 6. Assessment record

| Field | Entry |
| --- | --- |
| Breach ID | |
| Date / time aware | |
| 72-hour deadline | |
| Description | |
| Personal data categories | |
| Approximate number of individuals | |
| Special category or criminal offence data? | |
| Likely consequences | |
| Containment status | |
| Risk score and band | |
| Notify ICO? Yes / No + rationale | |
| Notify individuals? Yes / No + rationale | |
| Processor involved? | |
| International element? | |

---

## 7. ICO notification template

Submit via the ICO personal data breach reporting route. If full details are not yet known, notify in phases.

> **Organisation:** {{ORG_NAME}}  
> **Contact:** {{DPO_EMAIL}} / {{SECURITY_EMAIL}}  
> **Date became aware:**  
> **Description of the breach:**  
> **Categories and approximate number of individuals:**  
> **Categories and approximate number of records:**  
> **Likely consequences:**  
> **Measures taken or proposed:**  
> **Whether individuals have been / will be informed:**  
> **DPO contact:** {{DPO_EMAIL}}

Keep a copy of the submission and the ICO reference.

---

## 8. Individual notification template

> Subject: Important notice about your personal data  
>  
> We are writing to tell you about a personal data incident at {{ORG_NAME}} on [date].  
>  
> **What happened:** [plain English]  
> **What data was involved:** [categories]  
> **What we have done:** [containment]  
> **What you can do:** [practical steps, e.g. watch for phishing, reset passwords]  
> **Contact:** {{PRIVACY_EMAIL}}  
>  
> You can also complain to the Information Commissioner's Office (ico.org.uk).

---

## 9. Breach log (internal, Article 33(5))

Record **every** personal data breach, including those not notified to the ICO: facts, effects, remedial action, and the notification decision.

| Breach ID | Date aware | Personal data? | ICO notified? | Individuals notified? | Closed |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

---

## 10. After-action review

Within 10 working days of closure:

- root cause  
- control gaps (technical, process, supplier, AI)  
- ROPA / DPIA / vendor / AI register updates  
- training needs  
- residual risk owner and due date  

---

*{{ORG_NAME}} · Starter breach playbook · Not legal advice · {{PACK_DATE}}*
