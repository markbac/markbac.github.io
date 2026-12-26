---
title: "Engineering forms for Firmitas"
---

# Engineering forms for Firmitas

These are the detailed forms behind [*Firmitas*](../firmitas/index.md), worded for teams that build hardware, firmware and software. The book has [plainer versions](../firmitas/appendices/c-firmitas-instruments-and-templates.md), with everyday examples. Start there if you are new to them.

Copy each form into your own repository, and change it to suit. The chapter numbers below refer to *Firmitas*.

---

## 1. Conditional three-point estimate and assumption schedule

*Reference: Chapter 9 (Commitments, Estimates, and Honest Plans).*

```markdown
# Conditional Estimate: [Work Package / Programme Name]

- **Identifier:** EST-[YYYY]-[NNN]
- **Date / Baseline Version:** [YYYY-MM-DD] / v[1.0]
- **Commercial Target Date (External / Sponsor Goal):** [YYYY-MM-DD - kept visibly separate from engineering baseline]
- **Prepared by (Practitioner Leads):** [Names and disciplines - HW / FW / SW / QA]
- **Reviewed and Accepted by (Governance):** [Sponsor / Programme Lead]

## 1. Effort and Duration Forecast

| Discipline / Subsystem | Optimistic (O) | Most Likely (M) | Pessimistic (P) | Key Driver of Pessimistic Tail |
| :--- | :--- | :--- | :--- | :--- |
| Hardware / Electronics | [e.g. 10 wks] | [e.g. 14 wks] | [e.g. 22 wks] | [e.g. EMC chamber re-spin if filter fails] |
| Embedded Firmware | [e.g. 12 wks] | [e.g. 16 wks] | [e.g. 24 wks] | [e.g. Modem vendor stack stability] |
| Platform / Cloud Software | [e.g. 8 wks] | [e.g. 11 wks] | [e.g. 15 wks] | [e.g. Legacy ingestion API throughput] |
| System Integration & V&V | [e.g. 6 wks] | [e.g. 8 wks] | [e.g. 14 wks] | [e.g. Environmental test house slot] |
| **Critical-Path Duration** | **[XX wks]** | **[YY wks]** | **[ZZ wks]** | **Committed Band: [M to P contingency = WW wks]** |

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

| Risk ID | 1. Risk Event & Consequence | 2. Likelihood & Rationale | 3. Explicit Estimate Impact | 4. Single Named Owner | 5. Concrete Mitigation & Fallback Plan | 6. Trigger Date |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| RSK-01 | If [specific uncertain event], then [quantified impact on critical path or compliance]. | [Med - factual one-sentence rationale] | [+6 wks, £45k toward P] | [Single Name] | [Specific spike, dual-source layout, or pre-compliance test; fallback if triggered: execute contingency X]. | [YYYY-MM-DD] |
```

---

## 3. Active issues register (five mandatory fields)

*Reference: Chapter 10 (Risk, Issues, and the Register That Actually Works).*

When a risk materialises or an unforeseen blocker strikes today, remove it from the risk register and manage it here until resolved.

```markdown
# Active Issues Register: [Programme Name]

- **Last Reviewed:** [YYYY-MM-DD]

| Issue ID (Origin) | 1. Confirmed Condition & Live Impact | 2. Root Mechanism (Learning, Not Blame) | 3. Named Resolution Owner | 4. Committed Resolution Sequence & Target Date | 5. Immediate Baseline Impact & Escalation |
| :--- | :--- | :--- | :--- | :--- | :--- |
| ISS-01 (from RSK-03) | [What has failed right now and exact impact on current milestone or build]. | [Unacted risk / ambiguous requirement / untested assumption / external surprise]. | [Single Name] | [Step-by-step fix, containment, and closure date YYYY-MM-DD]. | [Exact schedule/budget move reflected today; leadership barrier removal needed within 48h]. |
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

*Reference: Chapter 13 (Architecture, Change, and Technical Debt Governance).*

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

**Scoring rule:** Score `Q1–Q25` as `2` (systemic), `1` (partial or heroic), or `0` (absent). Apply the five-minute evidence checks below: if you hesitate, or cannot produce concrete verifiable evidence within five minutes, score `0`. `Q26` is an unscored reality-calibration check.

**Not applicable (`N/A`):** Five questions ask about an event that a healthy programme may not have had: `Q3`, `Q5`, `Q16`, `Q24`, and `Q25`. Mark one `N/A` only if no such event has occurred in the past twenty-four months. For `Q25`, use however many challenged estimates you have; mark `N/A` only if there are none. An event that happened but left no evidence scores `0`, never `N/A`.

**Total:** Add the points, multiply by 25, and divide by the number of questions scored, rounding to the nearest whole number. With no `N/A` answers this is simply the sum. The result is always out of `50`, the same scale as *Utilitas* and *Venustas*.

| # | Diagnostic Question | Score (`0 / 1 / 2`; `N/A` where marked †) |
| :----- | :------------------------------------------------------------ | :------------: |
| **1** | **Commitments and planning** | |
| Q1 | Was your current delivery date set jointly with the people accountable for building and verifying it? | |
| Q2 | Does your live plan include a worst-case estimate tied to the specific named risks that would cause it? | |
| Q3† | When an engineering estimate last diverged materially from a commercial target, were both numbers preserved visibly in programme records? | |
| Q4 | Has a phase gate in your organisation ever paused, descoped, or stopped a programme because readiness evidence fell short? | |
| Q5† | When schedule or budget pressure was last applied, was the risk register formally updated to record the added risk? | |
| **2** | **Requirements and specifications** | |
| Q6 | Can you trace a mid-level requirement upward to its operational/contractual source and downward to its verification test case? | |
| Q7 | Are high-risk requirements specific enough that two engineers could not build materially incompatible implementations that both satisfy the text? | |
| Q8 | Are baselined specifications substantially free of catch-all escape words (*appropriate, adequate, suitable, as required, as necessary, etc.*, or `to-be-determined` markers)? | |
| Q9 | Was every baselined requirement agreed by both the stakeholder owning the need and the engineering lead owning implementation? | |
| Q10 | Does every requirement carry an explicit, deterministic pass/fail verification condition? | |
| Q11 | When a requirement changes, can you assess full impact across interfaces, derived constraints, tests, and estimates within one working day? | |
| **3** | **Architecture, knowledge, and capability** | |
| Q12 | Can an engineer who joined within the last three months find the written rationale for your three most consequential architectural decisions without asking a colleague? | |
| Q13 | Do you hold a current assessment of technical and domain capability gaps logged against programme milestones? | |
| Q14 | Does every deliberate technical debt entry carry bounded scope, a priced carrying cost, a scheduled repayment trigger, and joint sign-off? | |
| Q15 | If your three longest-serving engineers left tomorrow, are system constraints, ICDs, and design rationale preserved well enough to prevent archaeological stalls? | |
| Q16† | When your programme last lacked a critical-path skill, was the intervention matched honestly to criticality and runway rather than dumped onto unsupported on-the-job learning? | |
| **4** | **Delivery flow and operations** | |
| Q17 | Were operations, manufacturing, or field-support leads active in Phase 1 reviews early enough to shape day-two requirements? | |
| Q18 | Could operations diagnose and recover your three likeliest field incidents today using living runbooks and telemetry without waking the build team? | |
| Q19 | Do engineers have direct sight of real operational use rather than relying purely on commercial intermediaries? | |
| Q20 | Are deadline-driven workarounds logged immediately in the Technical Debt Register with an expiry trigger? | |
| **5** | **Leadership and governance** | |
| Q21 | Can engineers state without hesitation which decisions they own outright, which require peer ARB consultation, and which escalate to the board? | |
| Q22 | Has your governance forum materially improved or altered a major programme decision in the past quarter rather than merely recording sign-off? | |
| Q23 | Does your senior programme board spend the majority of its time deciding escalated issues and trigger-breaching risks rather than reviewing task status? | |
| Q24† | Following your last major programme miss, did accountability land on the governance decisions that set the constraints rather than solely on execution teams? | |
| Q25† | Over your last challenged estimates (up to three), did engineering's original most-likely figure prove closer to actual delivery duration than management's compressed target? | |
| | **Total Scored Readiness (points x 25 / questions scored; maximum `50`)** | **`__ / 50`** |
| **6** | **Reality calibration (unscored)** | |
| Q26 | *If you wrote down your twenty-five answers above and shared them anonymously with the engineers building the product, would they agree?* | *(Calibration)* |

[[CAPTION:Table]] Standalone 26-question Firmitas Delivery Diagnostic scorecard.

### Evidence checks

For an engineering programme, use these checks to decide whether an answer deserves its score. Allow five minutes for each.

| # | Evidence check |
| :--- | :------------------------------------------------------------ |
| Q1 | Name who set the date and who owns delivery. If they differ, produce the comparison between the team's conditional three-point estimate and the signed date, plus the recorded decision on the gap. |
| Q2 | Point to the worst-case figure, the named risk IDs pricing it, and each risk's single owner and trigger date today. |
| Q3 | Open the programme record now. If the engineering baseline was overwritten by the target date, score `0`. |
| Q4 | Name the programme, gate, and decision. If every historical gate passed on schedule, score `0`. |
| Q5 | Produce the compression decision alongside the matching risk register entry. |
| Q6 | Pick a non-trivial requirement you did not author and complete both traces within five minutes. |
| Q7 | Test your three highest-risk requirements against that standard right now. |
| Q8 | Run a text search across your specification; more than five occurrences per hundred requirements scores `0`. |
| Q9 | Sample three requirements at random and verify both names. |
| Q10 | Sample three requirements and state pass/fail bounds without interpretation or *"it depends"*. |
| Q11 | Check the actual turnaround and any missed downstream impacts on your last significant change. |
| Q12 | Test this directly against your ADR repository in under ten minutes. |
| Q13 | Open the assessment and point to at least one resourcing, pairing, or schedule decision it changed. |
| Q14 | Check your Technical Debt Register and verify all four conditions on every open entry. |
| Q15 | List what tacit critical knowledge remains undocumented today. |
| Q16 | Name the gap, the chosen intervention, protected slack/support provided, and the outcome. |
| Q17 | Name the Phase 1 review they attended and one baselined diagnostic or deployment requirement they originated. |
| Q18 | Walk those three scenarios with your operations lead now. |
| Q19 | Name the most recent direct operational observation or joint walkthrough and one design trade-off it informed. |
| Q20 | Locate your last three schedule workarounds in the register. |
| Q21 | Ask three engineers separately; conflicting answers or *"it depends"* scores `0`. |
| Q22 | Name the specific decision and how governance changed its course. |
| Q23 | Check the minutes and agenda timings of your last board review. |
| Q24 | Compare the root commitment/governance decision-maker against who absorbed the post-mortem blame. |
| Q25 | Compare original conditional estimates, compressed targets, and actual completion dates. |

[[CAPTION:Table]] What to look for before you score each question.

### Interpreting your total score

- **`0–13` (Stage 1 - Localised programme discipline):** Classic Chapter 1 conditions across most systems; insulate one bounded pilot programme with conditional estimates, trigger-dated registers, and exception-driven board agendas before attempting wider rollout.
- **`14–23` (Stage 1 - Localised programme discipline):** Delivery relies on personal heroics rather than sustainable systems; stabilise one pilot programme and stop compressing honest baselines.
- **`24–33` (Stage 2 - Cross-discipline alignment):** Reporting looks calmer than operational reality; address Dimensions 1 and 2 urgently and establish explicit RBS decomposition, versioned ICDs/ADRs, and in-team ARBs.
- **`34–43` (Stage 3 - Portfolio and commercial integration):** Capable foundation carrying active, localised risks; align fixed-price tender guardrails, pre-signed date protocols, and portfolio WIP limits.
- **`44–50` (Stage 4 - Enduring system stewardship):** Strong structural health; protect slack, audit against governance drift (Chapter 21), and extend focus into customer value economics (*Utilitas*) and architectural craft (*Venustas*).

---

## How much to use

The twelve principles do not change. How formal you are depends on what happens if you are wrong, how many people are involved and what the law asks for.

---

### 1. Three operating profiles: Minimal, Balanced, and Regulated

A very small team with an early idea does not need the whole framework (Chapter 22). It still needs honest ranges, visible risks and written agreements where hardware meets firmware.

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

#### Rules for choosing and transitioning profiles

1. **Match profile to consequence of failure, not company ego.** A startup building an implantable medical sensor operates in the **Regulated** profile from day one; an internal enterprise dashboard inside a defence contractor may legitimately run under the **Minimal** profile.
2. **Partition mixed-criticality systems deliberately.** Where architecture isolates safety- or compliance-critical functions behind a verified hardware or firmware boundary (Chapter 13), apply the **Regulated** profile strictly to the critical partition and boundary ICD while running non-critical cloud analytics under the **Balanced** profile.
3. **Never drop philosophy when lightening ceremony.** Simplifying a template into ten lines of Markdown is healthy tailoring; dropping trigger dates, hiding assumptions, or running at one hundred percent utilisation is governance decay.

---

### 2. Regulatory assurance as a continuous by-product

Many teams build first and collect the evidence at the end. They spend the last few months reconstructing reasons and links that nobody recorded.

These forms collect most of that evidence as you work:

- **Version-controlled RBS + automated test reports** provide live bidirectional traceability without manual spreadsheet maintenance (Chapters 11, 14, and 15).
- **ADRs + ICDs + in-team ARB records** provide contemporaneous design rationale, trade-off justification, and interface control (Chapters 13 and 16).
- **Six-field Risk Registers + Gate Decision Records** demonstrate active risk governance, competence-backed review, and explicit management accountability (Chapters 10, 14, and 16).

The [safety guideline](../guidelines/safety-regulatory-and-certification.md#how-the-firmitas-records-line-up-with-common-standards) compares these records with the main standards.
