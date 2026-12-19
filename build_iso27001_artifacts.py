import os

CONTROLS = [
    # A.5 Organizational controls (37)
    ("A.5.1", "Organizational", "Policies for information security"),
    ("A.5.2", "Organizational", "Information security roles and responsibilities"),
    ("A.5.3", "Organizational", "Segregation of duties"),
    ("A.5.4", "Organizational", "Management responsibilities"),
    ("A.5.5", "Organizational", "Contact with authorities"),
    ("A.5.6", "Organizational", "Contact with special interest groups"),
    ("A.5.7", "Organizational", "Threat intelligence"),
    ("A.5.8", "Organizational", "Information security in project management"),
    ("A.5.9", "Organizational", "Inventory of information and other associated assets"),
    ("A.5.10", "Organizational", "Acceptable use of information and other associated assets"),
    ("A.5.11", "Organizational", "Return of assets"),
    ("A.5.12", "Organizational", "Classification of information"),
    ("A.5.13", "Organizational", "Labelling of information"),
    ("A.5.14", "Organizational", "Information transfer"),
    ("A.5.15", "Organizational", "Access control"),
    ("A.5.16", "Organizational", "Identity management"),
    ("A.5.17", "Organizational", "Authentication information"),
    ("A.5.18", "Organizational", "Access rights"),
    ("A.5.19", "Organizational", "Information security in supplier relationships"),
    ("A.5.20", "Organizational", "Addressing information security within supplier agreements"),
    ("A.5.21", "Organizational", "Managing information security in the ICT supply chain"),
    ("A.5.22", "Organizational", "Monitoring, review and change management of supplier services"),
    ("A.5.23", "Organizational", "Information security for use of cloud services"),
    ("A.5.24", "Organizational", "Information security incident management planning and preparation"),
    ("A.5.25", "Organizational", "Assessment and decision on information security events"),
    ("A.5.26", "Organizational", "Response to information security incidents"),
    ("A.5.27", "Organizational", "Learning from information security incidents"),
    ("A.5.28", "Organizational", "Collection of evidence"),
    ("A.5.29", "Organizational", "Information security during disruption"),
    ("A.5.30", "Organizational", "ICT readiness for business continuity"),
    ("A.5.31", "Organizational", "Legal, statutory, regulatory and contractual requirements"),
    ("A.5.32", "Organizational", "Intellectual property rights"),
    ("A.5.33", "Organizational", "Protection of records"),
    ("A.5.34", "Organizational", "Privacy and protection of PII"),
    ("A.5.35", "Organizational", "Independent review of information security"),
    ("A.5.36", "Organizational", "Compliance with policies, rules and standards for information security"),
    ("A.5.37", "Organizational", "Documented operating procedures"),

    # A.6 People controls (8)
    ("A.6.1", "People", "Screening"),
    ("A.6.2", "People", "Terms and conditions of employment"),
    ("A.6.3", "People", "Information security awareness, education and training"),
    ("A.6.4", "People", "Disciplinary process"),
    ("A.6.5", "People", "Responsibilities after termination or change of employment"),
    ("A.6.6", "People", "Confidentiality or non-disclosure agreements"),
    ("A.6.7", "People", "Remote working"),
    ("A.6.8", "People", "Information security event reporting"),

    # A.7 Physical controls (14)
    ("A.7.1", "Physical", "Physical security perimeter"),
    ("A.7.2", "Physical", "Physical entry"),
    ("A.7.3", "Physical", "Securing offices, rooms and facilities"),
    ("A.7.4", "Physical", "Physical security monitoring"),
    ("A.7.5", "Physical", "Protecting against physical and environmental threats"),
    ("A.7.6", "Physical", "Working in secure areas"),
    ("A.7.7", "Physical", "Clear desk and clear screen"),
    ("A.7.8", "Physical", "Equipment siting and protection"),
    ("A.7.9", "Physical", "Security of assets off-premises"),
    ("A.7.10", "Physical", "Storage media"),
    ("A.7.11", "Physical", "Supporting utilities"),
    ("A.7.12", "Physical", "Cabling security"),
    ("A.7.13", "Physical", "Equipment maintenance"),
    ("A.7.14", "Physical", "Secure disposal or re-use of equipment"),

    # A.8 Technological controls (34)
    ("A.8.1", "Technological", "User endpoint devices"),
    ("A.8.2", "Technological", "Privileged access rights"),
    ("A.8.3", "Technological", "Information access restriction"),
    ("A.8.4", "Technological", "Access to source code"),
    ("A.8.5", "Technological", "Secure authentication"),
    ("A.8.6", "Technological", "Capacity management"),
    ("A.8.7", "Technological", "Protection against malware"),
    ("A.8.8", "Technological", "Management of technical vulnerabilities"),
    ("A.8.9", "Technological", "Configuration management"),
    ("A.8.10", "Technological", "Information deletion"),
    ("A.8.11", "Technological", "Data masking"),
    ("A.8.12", "Technological", "Data leakage prevention"),
    ("A.8.13", "Technological", "Information backup"),
    ("A.8.14", "Technological", "Redundancy of information processing facilities"),
    ("A.8.15", "Technological", "Logging"),
    ("A.8.16", "Technological", "Monitoring activities"),
    ("A.8.17", "Technological", "Clock synchronization"),
    ("A.8.18", "Technological", "Use of privileged utility programs"),
    ("A.8.19", "Technological", "Installation of software on operational systems"),
    ("A.8.20", "Technological", "Networks security"),
    ("A.8.21", "Technological", "Security of network services"),
    ("A.8.22", "Technological", "Segregation of networks"),
    ("A.8.23", "Technological", "Web filtering"),
    ("A.8.24", "Technological", "Use of cryptography"),
    ("A.8.25", "Technological", "Secure development life cycle"),
    ("A.8.26", "Technological", "Application security requirements"),
    ("A.8.27", "Technological", "Secure system architecture and engineering principles"),
    ("A.8.28", "Technological", "Secure coding"),
    ("A.8.29", "Technological", "Security testing in development and acceptance"),
    ("A.8.30", "Technological", "Outsourced development"),
    ("A.8.31", "Technological", "Separation of development, test and production environments"),
    ("A.8.32", "Technological", "Change management"),
    ("A.8.33", "Technological", "Test information"),
    ("A.8.34", "Technological", "Protection of information systems during audit testing"),
]

DEEP = {
    "A.5.1": ("Partially Implemented", "Policy Pack exists; formal approval, review cadence and communication not evidenced.", "High"),
    "A.5.9": ("Partially Implemented", "Cloud asset list exists; endpoint and SaaS inventory incomplete.", "High"),
    "A.5.12": ("Partially Implemented", "Data classification policy drafted; not yet applied to all data stores.", "Medium"),
    "A.5.15": ("Partially Implemented", "Access control policy exists; access review automation built but not operationalized.", "High"),
    "A.5.18": ("Partially Implemented", "Access rights reviewed ad hoc; no periodic recertification evidence.", "High"),
    "A.5.23": ("Partially Implemented", "Cloud services used; supplier security terms and cloud risk review incomplete.", "Medium"),
    "A.5.24": ("Partially Implemented", "IR plan exists; AI incident addendum and test cadence pending.", "Medium"),
    "A.5.31": ("Implemented", "Legal and regulatory register maintained; GDPR/PII obligations tracked.", "Low"),
    "A.6.3": ("Partially Implemented", "Security awareness training informal; no completion tracking or phishing simulation.", "Medium"),
    "A.6.7": ("Partially Implemented", "Remote working allowed; formal remote working policy not yet approved.", "Medium"),
    "A.7.4": ("Partially Implemented", "Office alarm/CCTV partially in place; monitoring review not documented.", "Low"),
    "A.8.2": ("Partially Implemented", "Admin access limited; no dedicated privileged access management tool.", "High"),
    "A.8.7": ("Implemented", "Endpoint protection deployed on managed laptops.", "Low"),
    "A.8.8": ("Partially Implemented", "Patch management ad hoc; no documented SLA or vulnerability scan cadence.", "High"),
    "A.8.13": ("Implemented", "Backups configured; restore test not yet documented.", "Medium"),
    "A.8.15": ("Partially Implemented", "Cloud logging enabled; central SIEM retention and alerting incomplete.", "High"),
    "A.8.16": ("Partially Implemented", "Monitoring limited; no 24/7 coverage or documented review.", "Medium"),
    "A.8.24": ("Partially Implemented", "TLS in transit; encryption at rest partial across data stores.", "Medium"),
    "A.8.25": ("Partially Implemented", "SDLC informal; secure coding checklist not adopted.", "Medium"),
    "A.8.32": ("Partially Implemented", "Change management via GitHub PR; no formal CAB or emergency change process.", "Medium"),
}

NA = {
    "A.7.6": "No secure areas requiring additional controls.",
    "A.8.30": "No outsourced development currently performed.",
    "A.8.33": "No production test information used outside test data controls.",
    "A.8.34": "No audit testing currently performed against production.",
}

POLICY_REF = {
    "A.5.1": "Startup Security Policy Pack Â§Governance",
    "A.5.10": "Acceptable Use Policy",
    "A.5.12": "Data Classification Policy",
    "A.5.15": "Access Control Policy",
    "A.5.18": "Access Control Policy / Access Review Automation",
    "A.5.24": "Incident Reporting Policy / Ransomware IR Playbook",
    "A.6.3": "Security Awareness (training plan)",
    "A.8.2": "Access Control Policy",
    "A.8.7": "Endpoint protection standard",
    "A.8.13": "Backup procedure",
}


def assessment_for(cid):
    if cid in NA:
        return ("Not Applicable", NA[cid], "N/A")
    if cid in DEEP:
        return DEEP[cid]
    return (
        "Partially Implemented",
        "Applicable to Brightloopâ€™s 50-person SaaS environment; partially documented in the Policy Pack; operation and evidence not yet verified.",
        "Medium",
    )


def write_scope():
    content = """# ISO/IEC 27001:2022 â€” ISMS Scope & Context

## Organization
Brightloop â€” fictional 50-person B2B SaaS startup.

## ISMS Scope
The ISMS covers the Brightloop production SaaS platform, corporate IT,
cloud infrastructure, and supporting people/processes.

Out of scope:
- Third-party data centers (covered via supplier controls)
- Personal devices not enrolled in MDM

## Interested parties
- Customers (confidentiality, availability)
- Employees (acceptable use, privacy)
- Regulators (GDPR/PII, contractual obligations)
- Suppliers (security requirements)

## Context
Brightloop operates a multi-tenant SaaS product on AWS, uses GitHub for
source control, Google Workspace for email, and Slack for internal comms.

## Legal / regulatory
- GDPR (EU personal data)
- Customer contractual security obligations
- SOC 2 expectations from enterprise customers
"""
    open("scope-and-context.md", "w", encoding="utf-8").write(content)


def write_matrix():
    lines = [
        "# ISO/IEC 27001:2022 Annex A â€” Current-State Matrix",
        "",
        "| Control | Name | Category | Current State | Gap | Priority |",
        "|---|---|---|---|---|---|",
    ]
    for cid, cat, name in CONTROLS:
        state, just, prio = assessment_for(cid)
        if state == "Implemented":
            gap = "No material gap"
        elif state == "Partially Implemented":
            gap = "Evidence / operating effectiveness gap"
        elif state == "Not Applicable":
            gap = "N/A"
        else:
            gap = "Control not implemented"
        lines.append(f"| {cid} | {name} | {cat} | {state} | {gap} | {prio} |")
    open("annex-a-2022-matrix.md", "w", encoding="utf-8").write("\n".join(lines))


def write_soa():
    lines = [
        "# Statement of Applicability (SoA) â€” ISO/IEC 27001:2022",
        "",
        "| Control | Name | Applicable | Justification | Implementation status | Policy / evidence reference |",
        "|---|---|---|---|---|---|",
    ]
    for cid, cat, name in CONTROLS:
        state, just, prio = assessment_for(cid)
        applicable = "No" if state == "Not Applicable" else "Yes"
        ref = POLICY_REF.get(cid, "Startup Security Policy Pack")
        lines.append(f"| {cid} | {name} | {applicable} | {just} | {state} | {ref} |")
    open("statement-of-applicability.md", "w", encoding="utf-8").write("\n".join(lines))


if __name__ == "__main__":
    write_scope()
    write_matrix()
    write_soa()
    print(f"Wrote scope-and-context.md, annex-a-2022-matrix.md, statement-of-applicability.md ({len(CONTROLS)} controls)")
