---
title: "Appendix D: Operating Profiles and Regulatory Assurance"
---

# Appendix D: Operating Profiles and Regulatory Assurance

A common objection to structured engineering governance is that a twelve-person startup cannot afford the ceremony of a rail-signalling supplier, while a rail-signalling supplier cannot survive the informality of a startup. Both observations are true, and neither invalidates Firmitas.

As Chapter 6 established, the **twelve principles** (the philosophy layer) never flex, whereas **operating profiles** adapt the weight and formality of the framework and local processes to match consequence of failure, team scale, and statutory obligation.

---

## 1. Three operating profiles: Minimal, Balanced, and Regulated

Chapter 22 noted an important boundary: very early-stage pre-product-market-fit startups rarely benefit from full multi-phase programme machinery while their core hypothesis changes weekly. Yet even a six-engineer team building a connected industrial prototype benefits immediately from the philosophy layer - honest three-point ranges, explicit assumptions, visible risks, bounded WIP, and written interface contracts where hardware meets firmware.

The table below defines how Firmitas scales across three operating profiles without compromising its underlying principles.

| Governance Dimension | Minimal Profile (Philosophy-Led / Early Stage) | Balanced Profile (Commercial Connected & Industrial Systems) | Regulated Profile (Safety-, Mission-, or Compliance-Critical) |
| :--- | :--- | :--- | :--- |
| **Typical Context** | 5–20 engineers, rapid discovery, low physical hazard, reversible software or benchtop hardware iterations. | 20–150+ engineers across hardware, firmware, and software; high commercial cost of field failure or recall. | Rail, aerospace, medical, automotive, nuclear, or critical national infrastructure subject to statutory audit. |
| **Commitments & Estimation (Ch 9)** | Lightweight three-point ranges (`O / M / P`) and bulleted assumption list in repository `README` or planning doc. | Formal Conditional Estimate and Priced Assumption Schedule signed off at Gate 1 and re-baselined on trigger events. | Formal Conditional Estimate integrated with independent verification, certification body lead times, and contractual milestones. |
| **Risk & Issues (Ch 10)** | Single shared Markdown table separating top 5–10 trigger-dated risks from active blockers; reviewed weekly. | Full six-field Risk Register and five-field Active Issues Register governing management-by-exception reviews. | Programme Risk Register linked formally to Technical Hazard Log, Failure Modes and Effects Analysis (FMEA), and Safety Case. |
| **Requirements (Ch 11)** | Concise problem statement, user intent, and testable acceptance bounds on critical physical/API limits. | Structured Requirement Breakdown Structure (RBS) with explicit non-functional budgets and bidirectional test links. | Full baselined RBS with formal hazard-derived safety requirements, strict change impact analysis, and 100% verification traceability. |
| **Architecture & Debt (Ch 13)** | Short ADRs for one-way doors; lightweight ICDs across hardware/firmware pins and payload schemas. | Versioned ADRs, executable ICD contract tests, in-team ARB reviews, and four-condition technical debt records. | Partitioned safety/security architecture, formal interface hazard analysis, configuration management baselines, and zero unapproved debt in critical partitions. |
| **Delivery Shell & Gates (Ch 14)** | Informal check-ins answering Gate 1–3 questions in 30 minutes before committing capital (e.g. PCB manufacture). | Explicit Gates 1, 2, and 3 with written Gate Decision Records and signed leadership risk acceptance. | Formal phase gates synchronised with independent assessor reviews, type-testing chamber slots, and statutory sign-off authorities. |
| **Quality & V&V (Ch 15)** | Automated CI build/test on every commit plus benchtop fault-injection smoke tests. | Continuous CI, hardware-in-the-loop (HIL) regression, pre-compliance EMC/environmental testing, and defect escape tracking. | Tool-qualified CI/HIL pipelines, structural code coverage by integrity level, independent verification team sign-off, and accredited lab certification. |

[[CAPTION:Table]] Scaling Firmitas governance across Minimal, Balanced, and Regulated operating profiles.

### Rules for choosing and transitioning profiles

1. **Match profile to consequence of failure, not company ego.** A startup building an implantable medical sensor operates in the **Regulated** profile from day one; an internal enterprise dashboard inside a defence contractor may legitimately run under the **Minimal** profile.
2. **Partition mixed-criticality systems deliberately.** Where architecture isolates safety- or compliance-critical functions behind a verified hardware or firmware boundary (Chapter 13), apply the **Regulated** profile strictly to the critical partition and boundary ICD while running non-critical cloud analytics under the **Balanced** profile.
3. **Never drop philosophy when lightening ceremony.** Simplifying a template into ten lines of Markdown is healthy tailoring; dropping trigger dates, hiding assumptions, or running at one hundred percent utilisation is governance decay.

---

## 2. Regulatory assurance as a continuous by-product

In poorly governed organisations, regulatory compliance is treated as a separate documentation project bolted onto the end of engineering execution. Engineers build the product under schedule pressure, and a quality or compliance team spends the final four months chasing retrospective design justifications, reconstructing missing requirement links, and explaining anomalies to external auditors. That pattern is slow, expensive, demoralising, and fragile.

Firmitas eliminates retrospective compliance sprints because its core delivery instruments satisfy the structural intent of major engineering standards continuously during normal work:

- **Version-controlled RBS + automated test reports** provide live bidirectional traceability without manual spreadsheet maintenance (Chapters 11, 14, and 15).
- **ADRs + ICDs + in-team ARB records** provide contemporaneous design rationale, trade-off justification, and interface control (Chapters 13 and 16).
- **Six-field Risk Registers + Gate Decision Records** demonstrate active risk governance, competence-backed review, and explicit management accountability (Chapters 10, 14, and 16).

---

## 3. Mapping Firmitas to major quality, safety, and security standards

The summary below shows how Firmitas instruments align by engineering intent with widely adopted international standards. It is an architectural alignment guide, not a substitute for reading the normative clauses of the applicable standard on a certified programme.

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
- **Firmitas alignment:** Versioned RBS, MISRA-compliant static analysis gates in CI, strict role independence at higher SIL bands within peer/independent verification workflows, and continuous Safety Case evidence assembly across Gates 1–3 (the templates are in Appendix C, and Appendix E tells the story of a safety-related programme in plain terms).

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
