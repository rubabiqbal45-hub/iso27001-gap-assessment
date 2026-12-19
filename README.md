# ISO 27001 Gap Assessment

A gap assessment of a fictional 50-person B2B SaaS company ("Brightloop" â€” same company as the Security Policy Pack and Risk Register projects) against 12 sampled ISO/IEC 27001:2022 Annex A controls, rated Implemented / Partially Implemented / Not Implemented, with a prioritized remediation roadmap.

This is the 10th project in my security portfolio, and the third in the GRC series. It's the natural next step after the Policy Pack and Risk Register â€” this project checks which of those earlier controls are actually operating, not just written down.

## Why this project matters

ISO 27001 is the standard most B2B clients, auditors, and investors ask about directly in security questionnaires. A gap assessment is the standard first deliverable before pursuing certification â€” it turns "we think we're secure" into a documented, honest answer: here's exactly what's in place, what's missing, and in what order we're fixing it.

## Gap summary (full detail and reasoning in [`REPORT.md`](REPORT.md))

| Status | Count |
|---|---|
| âœ… Implemented | 3 of 12 |
| âš ï¸ Partially Implemented | 6 of 12 |
| âŒ Not Implemented | 3 of 12 |

**The pattern:** controls that were easy to write as policy (access control, MFA, data classification) are genuinely in place. Controls that require an ongoing *process* â€” asset inventory, vendor risk review, active log monitoring, business continuity â€” are the ones still missing or incomplete. That's a realistic, common gap profile for an early-stage company, not a coincidence.

## Remediation roadmap

- **Immediate (0â€“3 months):** asset inventory, start of vendor risk review, turn on log alerting
- **Near-term (3â€“6 months):** security awareness training, incident response playbook, MDM enforcement, backup testing, change management
- **Medium-term (6â€“12 months):** business impact analysis and recovery objectives

Two of these gaps â€” vendor risk and business continuity â€” become the next two projects in this series.

## Skills demonstrated

- Mapping real organizational practices against a recognized industry standard (not an invented checklist)
- Honest three-tier status rating, distinguishing "written in a policy" from "actually enforced"
- Separating risk level from implementation status
- Building a sequenced, prioritized remediation roadmap rather than an unordered problem list

## Running it yourself

Take 10â€“15 ISO 27001 Annex A control areas (access control, backup, logging, vendor management, incident response, etc.), and for each one, honestly assess a real or fictional organization: does it exist, is it consistent, is it actually enforced? Rate the status, assign a risk level independent of how easy the fix is, and sequence the fixes into a roadmap rather than just listing them.

## 2022 Upgrade â€” Full Annex A + Statement of Applicability

Added in this upgrade:
- scope-and-context.md â€” ISMS scope, interested parties, context, legal/regulatory drivers
- nnex-a-2022-matrix.md â€” all 93 ISO/IEC 27001:2022 Annex A controls (A.5 Organizational, A.6 People, A.7 Physical, A.8 Technological) with current state, gap, and priority
- statement-of-applicability.md â€” all 93 controls with Applicable Y/N, justification, implementation status, and policy/evidence reference

The original 12-control deep-dive remains as detailed assessment; the 93-control matrix provides full Annex A coverage.

