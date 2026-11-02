---
title: "Appendix C: Firmitas Instruments and Templates"
---

# Appendix C: Firmitas Instruments and Templates

The templates in this appendix are designed to live in version control alongside engineering source material as plain-text Markdown files (Chapters 13 and 17). None of them exist for administrative completeness. Each instrument enforces a specific structural discipline from Part Two: separating commercial targets from conditional estimates, distinguishing future risks from active issues, recording irreversible decisions, and bounding cross-discipline interfaces.

Copy and adapt the formatting freely, provided you keep the mandatory fields intact. Removing fields such as **Trigger Date** on a risk register or **Invalidation Conditions** on an estimate strips the instrument of its governance function.

---

## 1. Conditional three-point estimate and assumption schedule

*Reference: Chapter 9 (Commitments, Estimates, and Honest Plans).*

```markdown
# Conditional Estimate: [Work Package / Programme Name]

- **Identifier:** EST-[YYYY]-[NNN]
- **Date / Baseline Version:** [YYYY-MM-DD] / v[1.0]
- **Prepared by (Practitioner Leads):** [Names and disciplines - HW / FW / SW / QA]
- **Reviewed and Accepted by (Governance):** [Sponsor / Programme Lead]

## 1. Effort and Duration Forecast

| Discipline / Subsystem | Optimistic (O) | Most Likely (M) | Pessimistic (P) | Key Driver of Pessimistic Tail |
| :--- | :--- | :--- | :--- | :--- |
| Hardware / Electronics | [e.g. 10 wks] | [e.g. 14 wks] | [e.g. 22 wks] | [e.g. EMC chamber re-spin if filter fails] |
| Embedded Firmware | [e.g. 12 wks] | [e.g. 16 wks] | [e.g. 24 wks] | [e.g. Modem vendor stack stability] |
| Platform / Cloud Software | [e.g. 8 wks] | [e.g. 11 wks] | [e.g. 15 wks] | [e.g. Legacy ingestion API throughput] |
| System Integration & V&V | [e.g. 6 wks] | [e.g. 8 wks] | [e.g. 14 wks] | [e.g. Environmental test house slot] |
| **Critical-Path Duration** | **[XX wks]** | **[YY wks]** | **[ZZ wks]** | **Committed Band: [e.g. M to P80 = WW wks]** |

## 2. Priced Assumption Schedule

| ID | Explicit Assumption | Owner to Verify | Verification Date | Impact if False |
| :--- | :--- | :--- | :--- | :--- |
| ASM-01 | [e.g. Selected MCU remains in stock with <= 8-week lead time] | [Procurement Lead] | [YYYY-MM-DD] | [+6 to +10 weeks PCB re-layout] |
| ASM-02 | [e.g. Customer supplies test harness protocol simulator by Week 4] | [Commercial Lead] | [YYYY-MM-DD] | [+3 weeks internal emulator build] |

## 3. Explicit Exclusions (Out of Scope)

- [Item 1 explicitly excluded from this forecast]
- [Item 2 explicitly excluded from this forecast]

## 4. Automatic Re-baselining Triggers

This estimate holds only while the assumptions above remain valid and active WIP limits are respected. Any failed assumption, unapproved scope addition, or unmitigated risk passing its trigger date requires formal re-baselining at the next governance review.
```

---

## 2. Actionable risk register (six mandatory fields)

*Reference: Chapter 10 (Risk, Issues, and the Register That Actually Works).*

A valid risk entry describes an **uncertain future event**, never a problem that has already happened. Every entry requires all six fields below; an entry without a **Trigger Date** or **Named Owner** is incomplete.

```markdown
# Programme Risk Register: [Programme Name]

- **Last Reviewed:** [YYYY-MM-DD]

| Risk ID | 1. Risk Event and Consequence (If X, then Y) | 2. Likelihood / Impact (Schedule & Cost) | 3. Named Owner | 4. Concrete Mitigation Action | 5. Trigger Date | 6. Pre-Agreed Contingency (If Triggered) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| RSK-01 | If [specific uncertain event], then [quantified impact on critical path or compliance]. | [Med] / [+6 wks, £45k] | [Single Name] | [Specific engineering spike, dual-source layout, or early pre-compliance test]. | [YYYY-MM-DD] | Promote to Active Issue Register; execute [specific fallback option] using contingency reserve. |
```

---

## 3. Active issues register (five mandatory fields)

*Reference: Chapter 10 (Risk, Issues, and the Register That Actually Works).*

When a risk materialises or an unforeseen blocker strikes today, remove it from the risk register and manage it here until resolved.

```markdown
# Active Issues Register: [Programme Name]

- **Last Reviewed:** [YYYY-MM-DD]

| Issue ID (Origin) | 1. Confirmed Condition and Baseline Impact | 2. Named Resolution Owner | 3. Immediate Containment and Resolution Plan | 4. Target Closure Date | 5. Governance Escalation Needed |
| :--- | :--- | :--- | :--- | :--- | :--- |
| ISS-01 (from RSK-03) | [What has failed right now and exact impact on current milestone or build]. | [Single Name] | [Step-by-step fix and interim workaround for blocked teams]. | [YYYY-MM-DD] | [Specific barrier, funding, or scope trade-off needed from leadership within 48h]. |
```

---

## 4. Phase gate decision record (Gates 1, 2, and 3)

*Reference: Chapters 8, 14, and 16.*

Gates exist to make an honest investment and risk decision based on verified evidence, never to rubber-stamp calendar dates.

```markdown
# Phase Gate Decision Record: [Gate 1: Foundation | Gate 2: Core | Gate 3: Validation]

- **Programme:** [Programme Name]
- **Date:** [YYYY-MM-DD]
- **Accountable Gate Chair:** [Name & Role]
- **Practitioner Leads Present:** [HW, FW, SW, Systems, QA Leads]

## 1. Evidence Verified Against Gate Criteria

- **Requirements & Traceability (RBS):** [Status + link to repository baseline]
- **Architecture & Boundary Contracts (ADRs / ICDs):** [Status + links]
- **Conditional Estimate & Slack Reserve:** [Current band: O / M / P + remaining reserve]
- **Verification & Quality Evidence:** [Test pass rates, pre-compliance results, defect escape trend]

## 2. Open Risks and Active Issues Requiring Explicit Acceptance

- [List any high-impact open risks or unresolved deviations carried across the gate]

## 3. Formal Gate Decision

- **Decision:** [ ] Proceed  [ ] Proceed with Accepted Conditions  [ ] Hold and Re-plan  [ ] Stop Programme
- **Binding Conditions / Scope Adjustments:** [Record exact trade-offs or funding authorised]
- **Risk Acceptance Sign-off:** By signing below, leadership explicitly accepts the residual risks listed in Section 2 rather than delegating unmitigated schedule compression to delivery teams.
  - **Signed:** [Accountable Sponsor] / [Engineering Lead]
```

---

## 5. Architecture Decision Record (ADR)

*Reference: Chapters 13 and 16.*

```markdown
# ADR-[NNNN]: [Short Noun Phrase Naming the Architectural Choice]

- **Date:** [YYYY-MM-DD]
- **Status:** [Proposed | Accepted | Superseded by ADR-XXXX]
- **Deciders:** [In-Team ARB members and domain leads]
- **Related Requirements / Risks:** [RBS IDs, Risk IDs]

## Context and Problem Statement

[State the technical, operational, commercial, and regulatory forces constraining this boundary in 3 to 6 sentences. Include hard budgets such as power, latency, memory, safety integrity, or unit BOM cost.]

## Considered Options

1. **[Option A]** - [1-2 sentence summary]
2. **[Option B]** - [1-2 sentence summary]
3. **[Option C]** - [1-2 sentence summary]

## Decision Outcome

Chosen option: **[Option X]**, because [concise technical and lifecycle rationale].

## Consequences and Trade-Offs

- **Positive:** [What becomes simpler, safer, or better isolated]
- **Negative / Accepted Cost:** [What becomes harder or constrained]
- **Re-evaluation Trigger:** Revisit this ADR if [specific assumption or scale threshold changes].
```

---

## 6. Interface Control Document (ICD) skeleton

*Reference: Chapters 11, 13, and 14.*

```markdown
# ICD-[NNN]: [Upstream Subsystem] to [Downstream Subsystem] Boundary

- **Version / Status:** v[1.0] / [Frozen for Iteration N]
- **Provider Owner:** [Team / Lead]
- **Consumer Owner:** [Team / Lead]

## 1. Physical, Electrical, or Transport Layer

- **Medium / Connector / Bus / Protocol:** [e.g. Isolated RS-485, SPI @ 8 MHz, TLS 1.3 over LTE-M]
- **Voltage / Framing / Polarity / MTU Bounds:** [Exact physical or transport limits]

## 2. Message Schema, Units, and Invariants

| Msg ID | Field | Type & Endianness | Engineering Units & Range | Invalid / Sentinel Value |
| :--- | :--- | :--- | :--- | :--- |
| 0x10 | [sample_temp_deci_c] | `int16_t` LE | `0.1 degC` (`-400` to `+850`) | `0x7FFF` (sensor fault) |

## 3. Timing, Concurrency, and Fault Behaviour

- **Nominal Rate & Worst-Case Latency:** [e.g. 10 Hz +/- 2 ms; timeout after 3 missed frames]
- **Checksum / Integrity Protection:** [e.g. CRC-32C / AEAD tag]
- **Safe Degraded State on Timeout or Corruption:** [Exact deterministic behaviour on both sides]

## 4. Independent Verification Contract

- **Stub / Emulator Artefact:** [Repo path to executable simulator or hardware test jig]
- **Contract Test Suite:** [Automated CI target verifying both sides against this ICD]
```

---

## 7. Deliberate technical debt record (four mandatory conditions)

*Reference: Chapter 13 (Architecture, Change, and Technical Debt as Governance Infrastructure).*

Unrecorded shortcuts are defects in engineering discipline, not technical debt. Legitimate debt requires all four conditions below before merge or gate passage.

```markdown
# Technical Debt Record: DEBT-[NNN]

- **Date Logged:** [YYYY-MM-DD]
- **Affected Component / Interface:** [Module, PCB rev, or ICD reference]

1. **Bounded Technical Compromise:** [Describe the exact tactical shortcut taken and confirm how blast radius is isolated behind a clean interface so it cannot leak into adjacent subsystems.]
2. **Quantified Carrying Cost:** [State the ongoing friction per iteration, operational constraint, or verification overhead incurred while this shortcut remains in place.]
3. **Explicit Repayment Trigger or Milestone:** [Specify the exact calendar milestone, volume threshold, or phase gate before which repayment work is scheduled in the baseline plan.]
4. **Joint Engineering and Commercial Sign-Off:**
   - **Technical Lead:** [Name - confirming containment]
   - **Programme / Product Sponsor:** [Name - accepting future repayment capacity]
```

---

## 8. Firmitas delivery diagnostic scorecard (26 questions)

*Reference: Chapter 20 (Assessing Readiness and Adopting Progressively).*

Score each item honestly from observable evidence over the past ninety days rather than policy documents:

- **`0` (Absent or inverted):** The practice does not exist, or the system actively rewards its opposite.
- **`1` (Partial or person-dependent):** Individual leads do this heroically, but schedule pressure routinely overrides it.
- **`2` (Systemic and durable):** Governance structures protect this behaviour even when commercial pressure rises.

| # | Diagnostic Question | Score (`0–2`) |
| :--- | :--- | :--- |
| **A** | **Commitments, Estimation, and Commercial Honesty** | |
| 1 | Are commercial targets explicitly distinguished from engineering delivery commitments until scope and risks are assessed? | |
| 2 | Do engineers doing the work produce conditional three-point estimates (`O / M / P`) rather than single-point dates? | |
| 3 | Are key planning assumptions written down, priced, and assigned verification dates? | |
| 4 | When scope or assumptions change materially, is the baseline schedule formally re-baselined rather than silently compressed? | |
| 5 | Does leadership maintain explicit no-bid or contract-renegotiation red lines for unpriced ambiguity? | |
| **B** | **Risk, Issues, and Information Flow** | |
| 6 | Are uncertain future risks separated cleanly from active present-day issues? | |
| 7 | Does every risk entry carry a concrete mitigation action, single owner, and hard **trigger date**? | |
| 8 | Do bad news and amber/red signals travel upward to decision-makers within days without career penalty? | |
| 9 | Are governance meetings run by exception, producing recorded decisions rather than passive "noted" status updates? | |
| **C** | **Requirements and Architectural Boundaries** | |
| 10 | Do specifications capture customer intent and testable acceptance bounds (including NFRs) before build commitment? | |
| 11 | Are cross-discipline boundaries (hardware, firmware, software, mechanical) governed by versioned ICDs and emulators? | |
| 12 | Are significant structural choices recorded in concise ADRs with explicit trade-offs and re-evaluation triggers? | |
| 13 | Is deliberate technical debt rare, isolated behind interfaces, and logged under all four mandatory governance conditions? | |
| **D** | **Flow, Slack, and Multi-Disciplinary Delivery** | |
| 14 | Does portfolio leadership enforce a hard cap on concurrent active programmes so teams are not split across competing priorities? | |
| 15 | Are team schedules planned below 80-85% direct task allocation to preserve operational and improvement slack? | |
| 16 | Do hardware, firmware, and software cadences synchronise cleanly through the three-phase delivery shell (Gates 1-3)? | |
| 17 | Are integration queues, review wait times, and decision latency measured and actively reduced? | |
| **E** | **Quality, Guardrails, and Assurance** | |
| 18 | Are testability, observability, and fault isolation designed into hardware and software from Structured Foundations (Phase 1)? | |
| 19 | Does regulatory or quality evidence accumulate continuously as a byproduct of engineering work rather than late paperwork sprints? | |
| 20 | Do architectural reviews operate through in-team ARBs and clear guardrails rather than slow external tribunals? | |
| 21 | Are AI-generated code, tests, and specifications subjected to independent verification and named human accountability? | |
| **F** | **People, Distributed Ownership, and Institutional Learning** | |
| 22 | Are distributed or multi-site teams given end-to-end subsystem ownership and written decision context rather than ticket handoffs? | |
| 23 | Are skill and domain-knowledge gaps tracked on the programme risk register as funded capability risks? | |
| 24 | Do management metrics track flow health, decision latency, and defect escape rather than individual velocity or utilisation? | |
| 25 | Do post-mortems examine governance commitments, assumptions, and incentives rather than blaming delivery execution? | |
| 26 | Have your strongest senior engineers remained engaged and vocal over the past twelve months rather than falling silent or leaving? | |
| | **Total Score (Maximum `52`)** | **`__ / 52`** |

[[CAPTION:Table]] Standalone 26-question Firmitas Delivery Diagnostic scorecard.

### Interpreting your total score

- **`0–17` (Fragile / Theatre-Driven):** Start exclusively with **Stage 1 Stabilisation** (Chapter 20): separate active issues from risks, cap portfolio WIP, and establish honest conditional bands on the single highest-risk programme. Do not roll out organisation-wide templates yet.
- **`18–34` (Transitional / Hero-Dependent):** Good local engineering is compensating for weak governance boundaries. Focus on **Stages 2 and 3**: enforce Gate 1 foundation criteria, versioned ICDs, trigger-dated risks, and reduced decision latency.
- **`35–52` (Systemically Solid):** Protect slack, audit against governance drift (Chapter 21), and extend focus into customer value economics (*Utilitas*) and deep architectural craft (*Venustas*).
