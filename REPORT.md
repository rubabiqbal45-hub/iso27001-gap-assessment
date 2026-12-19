# ISO 27001 Gap Assessment â€” Brightloop (Fictional SaaS Company)

**Company:** Brightloop â€” 50-person B2B SaaS startup. Assets: customer database, AWS infrastructure, employee laptops, GitHub repositories, Google Workspace accounts.
**Date:** 2026-11-30
**Standard referenced:** ISO/IEC 27001:2022, Annex A controls (sampled â€” not a full certification audit)

## 1. Purpose

ISO 27001 is the internationally recognized standard for building and running an Information Security Management System (ISMS). Before a company pursues certification â€” or before a big client/partner demands proof of it in a security questionnaire â€” a **gap assessment** is the standard first step: walk through a sample of the standard's required controls and honestly rate where the company actually stands, so leadership can see exactly what's missing and how to prioritize fixing it.

This is the natural next step after the Security Policy Pack and Risk Register: those two projects already put several of the controls below into place. This assessment checks which ones.

## 2. Key concepts used throughout

- **ISMS (Information Security Management System)** â€” the overall system of policies, processes, and controls a company runs to manage information security risk, not just a single tool or policy
- **Annex A control** â€” one of ISO 27001's named, numbered security controls (e.g. "Access control," "Backup") that an organization must either implement or formally justify not implementing
- **Gap** â€” the difference between what a control requires and what the company currently has in place
- **Implementation status** â€” rated per control as:
  - **Implemented** â€” fully in place and operating
  - **Partially Implemented** â€” something exists, but it's incomplete, inconsistent, or undocumented
  - **Not Implemented** â€” does not exist yet
- **Risk level** â€” how serious the gap is if left unaddressed, independent of how easy it is to fix
- **Remediation roadmap** â€” a prioritized, sequenced plan to close the gaps, not just a list of problems

## 3. Gap assessment

| # | Control Area (Annex A reference) | Current State | Status | Risk Level | Remediation Action |
|---|---|---|---|---|---|
| 1 | Access Control (A.5.15â€“A.5.18) | Least-privilege RBAC and quarterly access reviews defined in Access Control Policy | **Implemented** | Low | Maintain; audit evidence of reviews quarterly |
| 2 | Authentication (A.8.5) | MFA mandated for all accounts per Password Policy | **Implemented** | Low | Maintain; confirm MFA enforcement is technically enforced, not just written policy |
| 3 | Asset Inventory (A.5.9) | No formal, maintained inventory of hardware, software, and cloud assets exists | **Not Implemented** | High | Build and maintain an asset register (devices, SaaS accounts, cloud resources) with an owner assigned to each |
| 4 | Backup (A.8.13) | AWS database backups run automatically; laptops are not backed up; no backup restoration has ever been tested | **Partially Implemented** | Medium | Extend backup coverage to laptops (or mandate cloud-only storage of company data); test a full restoration at least annually |
| 5 | Security Awareness Training (A.6.3) | Ad hoc; new hires get a brief verbal mention, no recurring program | **Partially Implemented** | Medium | Stand up a recurring (at least annual) security awareness training program for all staff, with phishing-simulation testing |
| 6 | Supplier/Vendor Risk Management (A.5.19â€“A.5.22) | No formal vendor review process; SaaS tools (Slack, GitHub, Google Workspace) were adopted without a documented security review | **Not Implemented** | High | Build a vendor risk assessment process (this is Project 4 in this series) and retroactively review current vendors |
| 7 | Incident Response (A.5.24â€“A.5.28) | Incident Reporting Policy defines reporting and blameless culture, but no tested incident response runbook/playbook exists | **Partially Implemented** | Medium | Build a documented incident response playbook with defined roles and a tested tabletop exercise |
| 8 | Data Classification & Handling (A.5.12â€“A.5.13) | 4-tier classification policy exists and is documented | **Implemented** | Low | Maintain; spot-check that files/systems are actually labeled per policy |
| 9 | Logging & Monitoring (A.8.15â€“A.8.16) | AWS CloudTrail logging is enabled but logs are not actively reviewed or alerted on | **Partially Implemented** | High | Set up automated alerting on suspicious activity (e.g. failed logins, privilege changes); assign someone to review logs regularly |
| 10 | Physical/Device Security (A.7.9, A.8.1) | Full-disk encryption required by policy; no mobile device management (MDM) solution enforces it technically | **Partially Implemented** | Medium | Deploy an MDM or equivalent to technically enforce and verify encryption, screen-lock, and remote-wipe capability |
| 11 | Business Continuity / Disaster Recovery (A.5.29â€“A.5.30) | No documented business continuity plan or defined recovery time objectives | **Not Implemented** | High | Build a business impact analysis defining critical systems and recovery objectives (this is Project 5 in this series) |
| 12 | Change Management (A.8.32) | No formal review/approval process for infrastructure or code changes beyond standard GitHub pull requests | **Partially Implemented** | Medium | Formalize a lightweight change management process for production infrastructure changes specifically |

## 4. Gap summary

- **Implemented:** 3 of 12 (25%)
- **Partially Implemented:** 6 of 12 (50%)
- **Not Implemented:** 3 of 12 (25%)

The pattern here is a common and realistic one for an early-stage company: the controls that were easy to write as a policy (access control, data classification, MFA) are genuinely in place, because the Security Policy Pack project put them there. The controls that require an ongoing *process* â€” not just a written rule â€” are the ones still missing or incomplete: asset inventory, vendor risk, business continuity, and active log monitoring.

## 5. Remediation roadmap (priority order)

**Immediate (0â€“3 months) â€” High risk, foundational:**
1. Build and maintain an asset inventory (#3)
2. Begin a formal vendor risk review process (#6) â€” feeds directly into Project 4
3. Turn on alerting for existing AWS logs, not just passive collection (#9)

**Near-term (3â€“6 months) â€” Medium risk, process maturity:**
4. Stand up recurring security awareness training with phishing simulations (#5)
5. Build and test an incident response playbook (#7)
6. Deploy MDM to technically enforce device security, not just policy (#10)
7. Extend and test backups, including laptops (#4)
8. Formalize change management for infrastructure changes (#12)

**Medium-term (6â€“12 months) â€” Structural:**
9. Build a business impact analysis and recovery objectives (#11) â€” feeds directly into Project 5

**Already solid â€” maintain, don't rebuild:**
- Access control (#1), authentication/MFA (#2), data classification (#8)

## 6. What this demonstrates

- Mapping real organizational practices against a recognized industry standard (ISO/IEC 27001), not an invented checklist
- Honest, three-tier status rating â€” resisting the temptation to mark something "Implemented" just because a policy document mentions it, when no process or technical enforcement actually exists
- Separating **risk level** from **implementation status** â€” a control can be "Partially Implemented" but still High risk (e.g. logging collected but never reviewed)
- Producing a sequenced remediation roadmap instead of an unordered list of problems, and showing how this assessment's own gaps become the next two projects in the series (Vendor Risk Assessment, Business Impact Analysis)

