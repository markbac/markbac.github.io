---
title: AI Engineering Playbook
author: Mark Bacon
---

# AI Engineering Playbook

This shared companion playbook consolidates the artificial intelligence (AI) governance, lifecycle economics, and engineering craft guidance from all three volumes of the Vitruvian Engineering Trilogy into one operational reference:

- **[Book I: Firmitas](../firmitas/part-2-the-framework/18-commercial-context-ai-and-human-accountability.md)** — Governance, specification discipline, provenance, and human accountability.
- **[Book II: Utilitas](../utilitas/part-2-the-framework/09-physical-digital-lifecycle-total-cost-of-ownership.md)** — Full lifecycle Total Cost of Ownership (TCO) and verification economics.
- **[Book III: Venustas](../venustas/part-2-the-framework/13-clear-writing-living-models-and-friction-free-standards.md)** — Module depth, preventing comprehension bloat, and versioned agent invariants (`AGENTS.md`).

Each volume retains a concise, standalone summary of its own pillar so it remains usable offline in PDF or Word form. Use this playbook when setting a single, unified AI engineering policy across delivery, commercial, and technical teams.

**Put it to work:** the [skills for the playbook](skills/index.md) let an AI assistant apply it to your own projects.

---

## 1. Canonical ownership across cross-cutting trilogy topics

To avoid re-teaching shared mechanics across three volumes, every cross-cutting practice has one canonical owner per dimension:

| Cross-Cutting Topic | *Firmitas* (Governance & Accountability) | *Utilitas* (Economic Pricing) | *Venustas* (Technical Craft) |
| :--- | :--- | :--- | :--- |
| **AI-assisted engineering** | External-software-house supervision, adversarial V&V, provenance, named human sign-off (`Ch 18`) | 4-term lifecycle TCO: spec setup, QA verification tax, Yr 1–7 upkeep, tooling/inference op-ex (`Ch 9`) | Line-count austerity, preventing comprehension bloat, intellectual ownership, `AGENTS.md` + CI gates (`Ch 13`) |
| **Architecture Decision Records (`ADRs`)** | Decision authority, immutability, governance audit trail (`Ch 13, 16`) | Pricing cross-silo budget transfers and switching option value (`Ch 11, 14`) | Lightweight Docs-as-Code rationale and rotating authorship for shared mental models (`Ch 13, 15`) |
| **Interface Control Documents (`ICDs`)** | Cross-discipline contract freeze and change-impact control (`Ch 11, 13, 14`) | Pricing integration boundaries and closing asymmetric contract gaps (`Ch 7, 13`) | Narrow, SI-unit-explicit deep modules and executable virtual-target contract tests (`Ch 6, 7, 11`) |
| **Deliberate technical debt** | Four mandatory governance conditions, debt register, expiry triggers (`Ch 13`) | Pricing debt carrying cost into CFO-ready "Do Nothing" business cases (`Ch 16`) | Git hotspot forensics, seam carving, and mainline strangler rehabilitation (`Ch 10, 17`) |

[[CAPTION:Table]] Canonical ownership map for cross-cutting engineering disciplines across the Vitruvian Engineering Trilogy.

---

## 2. The operational mental model: AI as an external software house

Generative AI assistants and agentic coding tools dramatically lower the cost of drafting code, tests, scripts, and documentation. **As generation cost falls toward zero, the engineering bottleneck moves decisively upstream to specification clarity and downstream to independent verification.**

Govern every AI tool exactly as you would govern a fast, literal-minded **external software house**:

- Give an external contractor an unambiguous specification, clear architectural seams, and executable acceptance tests, and it delivers useful drafts rapidly.
- Hand it a vague prompt, and it silently fills every gap with plausible guesswork, writes tests that share the exact blind spots of its own implementation, ignores physical or operational edge cases, and returns polished-looking deliverables whose production defects remain your legal and operational liability.
- Above all, **you never outsource engineering judgement, system sign-off, or capability stewardship to an external supplier.**

```mermaid
flowchart LR
    SPEC["1. Human Specification<br>Testable bounds, ICDs,<br>AGENTS.md invariants"]
    AI["2. AI Generation<br>Untrusted candidate code,<br>tests, docs & scripts"]
    QA["3. Independent Verification<br>Static analysis, sanitisers,<br>adversarial tests & human review"]
    ACC["4. Named Human Sign-Off<br>Intellectual ownership,<br>provenance & accountability"]

    SPEC -->|"Explicit contract"| AI
    AI -->|"Candidate artefact"| QA
    QA -->|"Verified & understood"| ACC
    QA -.->|"Gap or bloat rejected"| SPEC

    style SPEC fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style AI fill:#FFF4CC,stroke:#B38F00,color:#4D3B00
    style QA fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style ACC fill:#EEEDFE,stroke:#534AB7,color:#3C3489
```

---

## 3. Governance and accountability rules (*Firmitas* pillar)

1. **Tighten specifications as generation accelerates.** Human engineers pause and ask questions when a requirement is ambiguous; AI tools invent a plausible assumption and emit five hundred lines of code in seconds. Testable requirements and versioned ICDs become *more* critical under AI acceleration, never less.
2. **Defeat automation bias with independent adversarial verification.** Polished formatting lulls tired reviewers into skimming. Never allow AI-generated unit tests derived from the same prompt to act as the sole verification of AI-generated implementation code; both inherit identical blind spots. Require independent failure-mode cases, boundary checks, static analysis, and real bench, staging, or hardware-in-the-loop (HIL) evidence calibrated to failure consequence.
3. **Track provenance and respect regulated tool qualification.** Under safety and assurance regimes (ISO 9001, IEC 61508, IEC 62304, ISO 26262, BS EN 50716, DO-178C, IEC 62443), probabilistic models are not qualified deterministic compilers. Wrap generated output inside deterministic verification gates and record provenance wherever compliance or safety assurance applies.
4. **Keep accountability and capability human.** Every merged pull request, requirement baseline, ADR, and automated pipeline carries a **named human engineer** accountable for its fitness. Treating AI speed as a reason to strip out senior engineers or stop developing junior engineers destroys the specification, verification, and systems-thinking competence the organisation depends on to stay safe.

---

## 4. Lifecycle economic pricing (*Utilitas* pillar)

Never evaluate an AI coding tool or automated workflow on initial typing speed alone. Price **all four lifecycle TCO terms** before scaling adoption across teams:

1. **Specification and context setup cost:** Engineering time spent maintaining crisp interface contracts, acceptance suites, and repository agent rules (`AGENTS.md`) tight enough that generated work solves the right problem.
2. **Immediate QA and review tax:** Senior engineering hours required to audit, static-analyse, fuzz, and integration-test generated diffs — often *higher* per thousand lines than peer-authored code because model defects fail quietly on concurrency, memory lifetime, security, or hardware timing invariants.
3. **Years 1–7 comprehension and maintenance carrying cost:** Code is read and debugged ten times more often than it is written. If uncurated AI output triples codebase volume with shallow wrappers nobody holds in their head, sustaining costs in Years 2 to 6 erase Year-0 authoring gains.
4. **Tooling, API inference, and pipeline op-ex versus verified friction saved:** Fund AI and test automation decisively when recurring verified savings (`engineering hours freed x loaded rate + avoided defect/delay cost`) comfortably exceed licences, inference spend, and QA overhead inside a realistic `6` to `18`-month window. Reject workflows that produce unowned volume faster today while silently mortgaging future maintenance capacity.

---

## 5. Architectural craft and comprehension gates (*Venustas* pillar)

Where AI most quietly erodes long-term engineering health is **comprehension bloat**: generating 450 lines of defensive, shallow pass-through wrappers where a thoughtful engineer seeing the underlying domain symmetry writes 65 plain lines. Enforce three craft rules on every AI-assisted pull request:

1. **Full intellectual ownership by the submitting engineer.** *"The assistant wrote it"* is never an acceptable answer in code or design review. If the author cannot walk a peer through every branch, timeout, lock, unit conversion, and failure mode on a blank whiteboard, the pull request is not ready to merge.
2. **Module depth and line-count austerity.** Reject speculative helper layers, duplicated boilerplate, and comments that merely restate variable names. Reward deleting unnecessary lines over generating raw volume.
3. **Versioned agent invariants and deterministic CI gates.** Store concise architectural rules, unit conventions, forbidden patterns, and build/test commands in versioned repository context files (`AGENTS.md` or equivalent), and route every AI-assisted diff through the exact same automated formatting, static analysis (`MISRA C:2025`, `clang-tidy`, `ruff`), runtime sanitisers, and behavioural test pyramid required of human code.

---

## 6. Copy-ready AI Pull Request and Governance Gate

Paste this lightweight check into repository pull-request templates or team working agreements:

```markdown
## AI-Assisted Change Gate
- [ ] **Specification & Scope:** Change satisfies explicit acceptance bounds / ICD without unrequested scope expansion.
- [ ] **Independent Verification:** Verified against independent tests (not solely tests generated in the same prompt as the code), plus automated lint/static analysis/sanitisers.
- [ ] **Line-Count Austerity:** No speculative wrapper classes, pass-through boilerplate, or redundant comments inflating cognitive load.
- [ ] **Intellectual Ownership:** Submitting engineer can explain every branch, concurrency/memory invariant, and failure mode without prompting the model.
- [ ] **Provenance (Regulated / Safety Only):** AI assistance recorded per project assurance profile; no sensitive IP or customer data leaked to unauthorised endpoints.
```

---

## 7. Scaling controls by consequence profile

| Operating Profile | Permitted AI Acceleration | Mandatory Verification & Craft Gate |
| :--- | :--- | :--- |
| **Exploratory / Spike (`< 2 yr`)** | Rapid prototypes, throwaway parsers, UI mock-ups, exploratory data scripts. | Fast host sanity tests; hard graduation rule — prototype code is never renamed into production without passing target profile gates. |
| **Pure-Software / Cloud-Native** | Service scaffolding, migration scripts, test fixtures, observability dashboards, refactoring drafts. | PR contract tests, static type/security scans, SAST/dependency checks, strict diff-size austerity, named human owner on-call for production SLOs. |
| **Commercial Physical-Digital Fleet** | Host test harnesses, protocol codec boilerplate, build/HIL scripts, non-safety application logic. | Host sanitiser/fuzz suite (`< 5 s`), virtual-target ICD tests, nightly automated HIL regression, strict flash/RAM/stack CI budgets, `AGENTS.md` invariants. |
| **Regulated / Safety-Critical (`SIL / DAL / Medical`)** | Offline analysis, requirements-consistency checks, independent test-vector generation, static-analysis triage. | Deterministic qualified toolchain boundary; zero unverified probabilistic output inside safety partitions; recorded provenance and independent human verification evidence per applicable standard (`IEC 61508`, `BS EN 50716`, `IEC 62304`, `ISO 26262`, `DO-178C`). |

[[CAPTION:Table]] Calibrating AI engineering controls proportionally to system consequence and operating profile.
