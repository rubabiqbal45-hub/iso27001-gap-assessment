# ISO/IEC 27001:2022 Gap Assessment, Statement of Applicability & ISMS Scope

A full ISO/IEC 27001:2022 assessment of a fictional 50-person B2B SaaS startup ("Brightloop" — same company as the Policy Pack and Risk Register projects), covering **all 93 Annex A:2022 controls** with a **Statement of Applicability (SoA)** and **ISMS scope & context**.

## What is in this repo

| File | Purpose |
|---|---|
| `annex-a-2022-matrix.md` | All 93 Annex A:2022 controls (A.5 Organizational, A.6 People, A.7 Physical, A.8 Technological) with current state, gap, and priority |
| `statement-of-applicability.md` | All 93 controls: Applicable Y/N, justification, implementation status, policy/evidence reference (89 Yes / 4 justified No) |
| `scope-and-context.md` | ISMS scope, exclusions, interested parties, legal/regulatory drivers (GDPR, customer contracts, SOC 2 expectations) |
| `REPORT.md` | Detailed assessment narrative, methodology, findings and remediation roadmap |
| `build_iso27001_artifacts.py` | Generator script for the 93-control matrix, SoA, and scope documents |

## Why this project matters

ISO/IEC 27001 is the standard most B2B clients, auditors and investors ask about directly in security questionnaires. A gap assessment and a Statement of Applicability are the first deliverables before pursuing certification — they turn "we think we're secure" into a documented, honest answer: what's in place, what's missing, and in what order we're fixing it.

## Summary

- **93 Annex A:2022 controls** assessed across all four control categories
- **89 applicable / 4 Not Applicable** with rationale
- Most controls are **Partially Implemented** — policy exists, operating evidence does not (a realistic result for a 50-person startup)
- Prioritized remediation roadmap: Immediate → Near-term → Medium-term
