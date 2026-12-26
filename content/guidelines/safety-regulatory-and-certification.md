---
id: EG-023
title: "Safety, regulatory and certification"
status: draft
owner: "Regulatory lead"
version: 0.1.0
part: "Release, risk and compliance"
related: [EG-003, EG-006, EG-021, EG-022]
review-by: 2027-09-30
supersedes:
---

# Safety, regulatory and certification

- **Owner:** Regulatory lead
- **Applies to:** All products and changes subject to safety, legal or certification requirements
- **Enforcement:** Change impact assessment, release criteria, audits
- **Related:** [EG-003](quality-policy-and-attributes.md), [EG-006](requirements-and-traceability.md), [EG-021](release-update-and-production.md), [EG-022](security-and-data-protection.md)

> **Note:** Rules marked *(core)* apply to every product and cannot be tailored. Other rules, and all numeric values, are proposed defaults that a product may tailor in its conformance profile ([EG-001](guidelines-governance.md)).

## Purpose

Make compliance a by-product of the way we work: obligations known and traced, evidence produced by the pipeline, and changes assessed for their effect on certified baselines.

## Rules

1. **REG-01** Applicable standards and regulations MUST be identified per product and market and recorded in a compliance register with an owner. This includes, where relevant, safety, legal metrology, radio, electromagnetic compatibility and cybersecurity obligations.
1. **REG-02** The compliance register MUST map each obligation to requirements, evidence, owner and status.
1. **REG-03** Regulatory obligations MUST be captured as requirements with verification methods and traced like any other ([EG-006](requirements-and-traceability.md)).
1. **REG-04** Evidence MUST be produced as a by-product of the process and stored in the release evidence pack (REL-04). It MUST NOT be assembled by hand at the end.
1. **REG-05** Every change touching a certified or regulated item MUST have a change impact assessment classifying it as no impact, notify or re-certify. Regulated components MUST be identified in CODEOWNERS, and the PR template asks the question.
1. **REG-06** The certified baseline (firmware and hardware versions) MUST be recorded. Changes outside it trigger assessment. Where applicable, regulated software SHOULD be separated architecturally from the rest.
1. **REG-07** Where a safety integrity level applies, the safety lifecycle of the chosen standard MUST be followed: hazard analysis, safety requirements, integrity level allocation, independence of verification and required coverage criteria. The chosen standard is recorded in an ADR.
1. **REG-08** Tools used for certified builds MUST be qualified or validated to the level required, and the toolchain frozen for the certified release.
1. **REG-09** Records MUST be retained and retrievable within an agreed time. Internal audits MUST be held at least annually against these guidelines and applicable standards, and findings tracked as defects.
1. **REG-10** Contact with notified bodies and test houses MUST be owned by a named person. Setup images and tools supplied for test are versioned and released like any other artefact.
1. **REG-11** Upcoming regulatory changes SHOULD be reviewed at least quarterly, with impact notes fed to planning.
1. **REG-12** Technical files MUST be maintained as documentation as code ([EG-004](documentation-as-code.md)) and versioned with the release.
1. **REG-13** Team members working on regulated areas MUST have the relevant compliance training recorded ([EG-026](competence-tooling-and-onboarding.md)).

## Change impact classes

| Class | Meaning | Action |
|-------|---------|--------|
| No impact | Outside certified scope, does not affect certified behaviour | Record rationale in the PR |
| Notify | Within scope but does not change certified behaviour | Notify the regulatory lead, record in evidence pack |
| Re-certify | Changes certified behaviour or scope | Plan re-assessment before release |

## How the Firmitas records line up with common standards

The summary below shows how the [forms for *Firmitas*](../templates/trilogy-firmitas.md) align by engineering intent with widely adopted international standards. It is an architectural alignment guide, not a substitute for reading the normative clauses of the applicable standard on a certified programme. The chapter numbers refer to *Firmitas*.

### ISO 9001 (Quality management systems)

- **Core statutory intent:** Consistent delivery of products meeting customer and regulatory requirements through leadership accountability, process control, risk-based thinking, documented evidence, and continual improvement.
- **Firmitas alignment:** Leadership system ownership (Chapter 7), customer-intent RBS (Chapter 11), trigger-dated risk and issue management (Chapter 10), phase gate evidence records (Chapter 14), and systemic root-cause learning (Chapters 5, 19, and 21) satisfy ISO 9001's operational clauses without creating a parallel bureaucracy.
- **Edition note:** `ISO 9001:2026` replaced `ISO 9001:2015` in September 2026. Existing 2015 certificates run through a transition period, so agree the changeover date with your certification body.

### IEC 61508 (Functional safety of E/E/PE safety-related systems)

- **Core statutory intent:** Lifecycle management of systematic and random hardware/software failures across Safety Integrity Levels (`SIL 1` to `SIL 4`), combining V-model specification/verification rigour with quantified hardware fault tolerance.
- **Firmitas alignment:** Phase 1 (Structured Foundations) establishes the safety concept, hazard allocation, and partitioned architecture; Phase 2 executes iterative V-cycles on every increment with continuous HIL verification; Phase 3 executes formal system safety validation prior to release (Chapters 14 and 15).

### BS EN 50126, EN 50716, and EN 50129 (Railway RAMS, software, and signalling safety)

- **Core statutory intent:** Demonstration of Reliability, Availability, Maintainability, and Safety (RAMS) (`EN 50126`), integrity-graded software development (`EN 50716`, which replaced `EN 50128` and `EN 50657` in 2023), and structured Safety Case evidence (`EN 50129`) alongside the environmental and EMC standards for the location: `BS EN 50125-3` and `BS EN 50121-4` for wayside signalling and telecommunications equipment, and `BS EN 50155` for electronics on rolling stock.
- **Edition note:** Software already developed under `EN 50128` or `EN 50657` keeps its standing under `EN 50716`'s transition clause. Confirm the edition with your assessor before baselining the safety plan.
- **Firmitas alignment:** Versioned RBS, MISRA-compliant static analysis gates in CI, strict role independence at higher SIL bands within peer/independent verification workflows, and continuous Safety Case evidence assembly across Gates 1–3.

### ISO 26262 (Road vehicles - functional safety)

- **Core statutory intent:** Hazard analysis and risk assessment producing Automotive Safety Integrity Levels (`ASIL A` to `ASIL D`), freedom from interference across mixed-criticality ECUs, and rigorous hardware-software interface (HSI) specification.
- **Firmitas alignment:** Firmitas ICDs map directly onto the ISO 26262 Hardware-Software Interface specification, while architectural guardrails and ADRs document freedom-from-interference partitioning and safety mechanisms (Chapters 11, 13, and 16).

### IEC 62304 (Medical device software lifecycle processes)

- **Core statutory intent:** Software safety classification (`Class A, B, C`), risk control measures integrated with `ISO 14971`, `SOUP` (Software of Unknown Provenance) and third-party component governance, configuration management, and verified problem resolution.
- **Firmitas alignment:** Explicit supervision of third-party and AI-generated code (Chapter 18), deterministic build reproducibility, defect escape containment, and traceable change governance (Chapters 13 and 15).

### RTCA DO-178C / EUROCAE ED-12C (Airborne systems software certification)

- **Core statutory intent:** Objective-based assurance across Design Assurance Levels (`DAL A` to `DAL E`), requiring strict traceability from high-level requirements through low-level design to source code, executable object code, and structural coverage (`MC/DC` at `DAL A`).
- **Firmitas alignment:** Eliminating implementation bias in requirements (Chapter 11) and enforcing continuous Docs-as-Code traceability spines ensure that requirement-based testing and structural coverage gaps surface in weekly iterations rather than failing Stage of Involvement (`SOI`) audits months later.

### IEC 62443 (Industrial and connected system cybersecurity)

- **Core statutory intent:** Secure-by-design development lifecycle (`IEC 62443-4-1`) and technical security levels (`SL 1` to `SL 4`) covering threat modelling, cryptographic identity, least privilege, vulnerability handling, and authenticated field updates.
- **Firmitas alignment:** Security threat bounds and day-two fleet update mechanics are captured as first-class non-functional requirements during Phase 1 (Chapter 11), enforced as architectural guardrails (Chapter 16), and verified continuously in automated pipelines (Chapter 15).

## Compliance

| Rule | Checked by |
|------|------------|
| REG-02, REG-03 | Compliance register audit, trace report |
| REG-04 | Release evidence pack completeness check |
| REG-05, REG-06 | CODEOWNERS on regulated paths, PR template, review |
| REG-09 | Annual internal audit |

## Checklist

Tick an item when it is true for your project. Rule IDs point to the detail above.

- [ ] Applicable standards and regulations are identified in a compliance register (REG-01)
- [ ] The register maps obligations to requirements, evidence, owner and status (REG-02)
- [ ] Regulatory obligations are captured as requirements and traced (REG-03)
- [ ] Evidence is produced by the pipeline into the evidence pack (REG-04)
- [ ] Changes to certified items have a change impact assessment (REG-05)
- [ ] The certified baseline is recorded and regulated software is separated where applicable (REG-06)
- [ ] The safety lifecycle is followed where an integrity level applies (REG-07)
- [ ] Tools for certified builds are qualified or validated and frozen (REG-08)
- [ ] Records are retained, audits held annually and findings tracked (REG-09)
- [ ] Test house and notified body contact is owned by a named person (REG-10)
- [ ] Regulatory changes are reviewed quarterly (REG-11)
- [ ] Technical files are maintained as docs as code (REG-12)
- [ ] Compliance training is recorded (REG-13)

**As Markdown.** To copy it into an issue, a pull request or a review record:

```markdown
- [ ] Applicable standards and regulations are identified in a compliance register (REG-01)
- [ ] The register maps obligations to requirements, evidence, owner and status (REG-02)
- [ ] Regulatory obligations are captured as requirements and traced (REG-03)
- [ ] Evidence is produced by the pipeline into the evidence pack (REG-04)
- [ ] Changes to certified items have a change impact assessment (REG-05)
- [ ] The certified baseline is recorded and regulated software is separated where applicable (REG-06)
- [ ] The safety lifecycle is followed where an integrity level applies (REG-07)
- [ ] Tools for certified builds are qualified or validated and frozen (REG-08)
- [ ] Records are retained, audits held annually and findings tracked (REG-09)
- [ ] Test house and notified body contact is owned by a named person (REG-10)
- [ ] Regulatory changes are reviewed quarterly (REG-11)
- [ ] Technical files are maintained as docs as code (REG-12)
- [ ] Compliance training is recorded (REG-13)
```


## Applying to personal projects and AI agents

### Personal projects

Starts at the **Full** profile (see [personal-projects.md](personal-projects.md)). Adopt only if the project is subject to a regulation or safety standard (for example radio, mains-connected, medical, or sold as a product). Otherwise record 'not applicable' in ADR-0001.

### AI agents

- Do not modify code, data or configuration in certified or regulated areas unless the task says so, and flag the change impact class in the PR (REG-05).
- Do not change tools or toolchain versions for certified builds (REG-08).
