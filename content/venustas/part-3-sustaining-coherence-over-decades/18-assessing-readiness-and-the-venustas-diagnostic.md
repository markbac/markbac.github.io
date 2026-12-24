---
title: "Chapter 18: Assessing Readiness and the Venustas Diagnostic"
---

# Chapter 18: Assessing Readiness and the Venustas Diagnostic

Every engineering team likes to believe its architecture is modular and its standards are sound. Living repositories, lab queues, and engineer calendars tell a more honest story.

The **Venustas Craft and Coherence Diagnostic** evaluates twenty-five observable properties across five domains (plus an unscored twenty-sixth personal mirror). Score each question strictly from real repositories, schematics, CI logs, and calendars over the **past ninety days**:

- **`2` (Yes - Systemic):** True across active mainlines and protected during schedule pressure.
- **`1` (Partial - Pockets):** Present in newer components or defended heroically by one or two leads, but absent elsewhere.
- **`0` (No - Absent or Decaying):** Routine tactical drift, manual queues, or shelfware ceremony dominate.

*(A compact single-table scorecard appears in Appendix C.)*

---

## Domain 1: Deep modules, conceptual integrity, and variants (`Q1–Q5`)

- **Q1.** Can a newly joined mid-level engineer read the living overview of a core subsystem, open its module header, and explain its invariants and ownership within one hour without summoning its original author?
  *Evidence check:* Ask your most recent joiner to walk through the last module they modified.
- **Q2.** Do internal interfaces hide silicon, database, and protocol secrets behind narrow, SI-unit-explicit contracts rather than leaking raw register counts or chatty setup sequences?
  *Evidence check:* Sample three core headers/interfaces for leaked vendor types or unscaled raw integers.
- **Q3.** Are customer, regional, and PCB variations driven through clean HAL bindings and validated policy data rather than `#ifdef` customer/board forks scattered across domain code (`0` domain `#ifdef` forks)?
  *Evidence check:* Count `#ifdef` / `#if defined` directives inside `src/domain` or application directories.
- **Q4.** Is architectural coherence stewarded by active, bought-in **in-team ARB** practitioners rather than either local anarchy or detached external tribunals?
  *Evidence check:* Check whether ARB reviewers actively ship/steward code and hardware inside the product stream.
- **Q5.** Are new languages, frameworks, or major dependencies gated by empirical proof that they solve a real active problem and lower multi-year development + maintenance cost?
  *Evidence check:* Inspect the ADR for the last major technology addition.

---

## Domain 2: Cross-discipline co-design and physical interfaces (`Q6–Q10`)

- **Q6.** Do electronics, mechanical, firmware, and manufacturing leads co-sign pin muxing, interrupt/DMA budgets, thermal paths, and RF keep-outs *before* PCB layout and enclosure CAD freeze?
  *Evidence check:* Review Gate 1 / Rev A schematic sign-off participants and pin-allocation records.
- **Q7.** Do production PCBs include firmware-readable hardware revision straps, software-controllable peripheral reset switches, early brown-out interrupts, and accessible `SWO/UART` trace pads?
  *Evidence check:* Inspect your latest production schematic against those four provisions.
- **Q8.** Are embedded concurrency and memory deterministic (explicit table-driven state machines, static/pool allocation, non-blocking ISRs, CI-enforced flash/RAM/stack budgets)?
  *Evidence check:* Check CI build gates for stack/flash budget enforcement and grep for ad-hoc dynamic allocation.
- **Q9.** Are firmware-to-cloud and inter-MCU wire contracts versioned, schema-generated (`e.g. CBOR / Protobuf`), and backward-compatible across multi-year fleet coexistence?
  *Evidence check:* Verify whether cloud and firmware can deploy out of lockstep without version-string hacks.
- **Q10.** Are Design for Manufacture and Test (`DFM / DFT`, `< 45s` factory test) and gloved `< 10m` field serviceability (keyed *poka-yoke* connectors, single-side pogo pads, captive fasteners) engineered in from Phase 1?
  *Evidence check:* Time an end-of-line factory test and a simulated wet-glove field unit swap.

---

## Domain 3: Forensics, tiered verification, and self-explaining diagnostics (`Q11–Q15`)

- **Q11.** Does the team run periodic `Git` hotspot, temporal-coupling, and author bus-factor forensics to target refactoring where churn meets complexity?
  *Evidence check:* Name your top three verified change hotspots and any `Bus Factor <= 1` critical modules today.
- **Q12.** Does `>= 75%` of domain, state-machine, and protocol logic compile and run off-target on a developer laptop in **under five seconds** (`with sanitisers/fuzzing`)?
  *Evidence check:* Run the local host test command on a fresh clone with target hardware unplugged.
- **Q13.** Do pull requests execute automated virtual-target / executable `ICD` contract emulators before merge, backed by nightly automated **Hardware-in-the-Loop (`HIL`) physical fault injection**?
  *Evidence check:* Check when brown-out power ramping and sensor-open fault injection last ran automatically.
- **Q14.** Are unit/module tests written against public behavioural contracts using stateful fakes rather than brittle internal call-sequence mocks that break during refactoring?
  *Evidence check:* Inspect five test files for internal private-helper mocking.
- **Q15.** Do deployed units record persistent post-mortem **Crash Tombstones** (`reset cause, PC/LR, commit SHA, rail mV, last 16 FSM transitions`) and monotonic boundary health counters that eliminate "No Fault Found" guesswork?
  *Evidence check:* Pull the diagnostic payload from the last three field returns.

---

## Domain 4: Living models, friction-free standards, and AI readability (`Q16–Q20`)

- **Q16.** Do concise C4 Context/Container/Component diagrams-as-code, `arc42` summaries, and `ADRs` live in Git alongside source code, reviewed in PRs and built automatically in CI?
  *Evidence check:* Compare `/docs` architecture diagrams against current production topology for drift.
- **Q17.** Are `100%` of code formatting and mechanical static-analysis checks (`clang-format, MISRA/clang-tidy, ruff`) automated pre-review so human PR reviews focus strictly on design clarity and invariants?
  *Evidence check:* Sample twenty recent PR review threads for manual style/formatting nitpicks.
- **Q18.** Do engineers genuinely value the organisation's engineering standards because they **reduce daily friction** rather than treating them as audit-week shelfware?
  *Evidence check:* Ask three working engineers privately when a standard or template last saved them time.
- **Q19.** Is AI-generated code held to strict line-count austerity, module depth, and human comprehension ownership (every submitting engineer able to explain every invariant)?
  *Evidence check:* Review recent AI-assisted PRs for verbose pass-through bloat.
- **Q20.** Are legacy improvements executed via progressive seam + characterisation-test strangler steps on mainline rather than multi-quarter feature-freezing "Big Rewrites"?
  *Evidence check:* Check how active technical debt/hotspot retirement is being delivered today.

---

## Domain 5: Cognitive load, dual systems leadership, and humane focus (`Q21–Q25`)

- **Q21.** Are stream, complicated-subsystem, and platform team boundaries aligned to modular seams so each team's scope fits comfortably inside human working memory?
  *Evidence check:* Count how many separate repositories/teams must coordinate to ship a typical feature.
- **Q22.** Across multi-site or distributed locations, do teams hold peer-to-peer end-to-end subsystem ownership rather than ticket-handoff hierarchies?
  *Evidence check:* Inspect cross-site PRs and `ICD` ownership splits.
- **Q23.** Do internal developer platforms and HIL tools earn voluntary adoption by being the fastest, lowest-friction path rather than relying on management mandates?
  *Evidence check:* Ask stream leads whether shared platform tools speed them up or slow them down.
- **Q24.** Are senior/principal engineers actively mentoring via collaborative boundary critiques and rotating `ADR` authorship (`dual systems thinking`, maintaining `Bus Factor >= 3` on critical subsystems) rather than acting as lone heroic bottleneck fixers?
  *Evidence check:* Check bus-factor trends and who authored the last five `ADRs`.
- **Q25.** Do engineers have at least **three to four uninterrupted hours of meeting-free deep work daily**, free from status-readout call sprawl?
  *Evidence check:* Open the actual calendars of four senior/mid engineers from last week.

---

## Question 26 (Unscored): The personal mirror

> **Q26.** *Look at the last module, hardware interface, or engineering standard you personally wrote or approved: did you leave behind something plain, clear, and simpler for a stranger to maintain in Year 5 - or did you indulge cleverness, skip host testability, or add ceremony friction?*

---

## Progressive rehabilitation and adoption stages

| Diagnostic Score | System Reality | Immediate 90-Day Focus |
| :--- | :--- | :--- |
| **`0–16` (Freezing / High Friction)** | `#ifdef` forks, lab bottlenecks, fragmented calendars, departing veterans. | **Stage 1 (Breathing Room):** Carve `3h` daily no-meeting maker blocks; run Git hotspot + bus-factor forensics; extract the `#1` hotspot behind a host-compilable seam (`< 3s` test loop). |
| **`17–25` (Local Craft Pockets)** | Strong individual modules undermined by leaky cross-discipline seams and manual testing. | **Stage 2 (Co-Design & Seams):** Enforce cross-discipline co-design freezes (PCB/FW/Mech or API/SLO/CI), persistent Crash Tombstones or structured traces, and automated virtual-target / contract tests. |
| **`26–33` (Living Guardrails)** | Core seams hold, yet variant forks, shelfware standards, or bus-factor concentration remain. | **Stage 3 (Living Spine):** Automate formatting and static analysis (`MISRA`/SAST) in CI, move C4/`arc42`/ADRs into Git, retire `#ifdef` forks into signed policy data, and pair to lift `Bus Factor >= 3`. |
| **`34–50` (Enduring Venustas)** | Deep modules, fast host tests, automated fault injection, thriving stewards. | **Stage 4 (Multi-Generation Mastery):** Grow next-wave dual-systems principals, audit platform friction quarterly, and compound reusable capability primitives across product generations. |

[[CAPTION:Table]] Progressive four-stage Venustas adoption roadmap matched to diagnostic score.

The same bands, on the 50-point scale:

```segments
title: Venustas diagnostic score, out of 50
17 | 0 to 16 | Freezing. Stage 1 | red
9 | 17 to 25 | Local craft pockets. Stage 2 | amber
8 | 26 to 33 | Living guardrails. Stage 3 | blue
17 | 34 to 50 | Enduring Venustas. Stage 4 | green
```
[[CAPTION:Figure]] The four score bands and the stage to start with.

---

## Carving out an insulated 90-day Venustas pilot

When broader organisational culture still equates busy calendars and massive design binders with rigour, launch **Venustas Stage 1** inside one insulated product stream before asking for division-wide policy changes:

1. **Bound one high-churn product stream:** Pick one active revenue-generating product line where slow adaptations and lab or CI bottlenecks are already visible to management.
2. **Shield maker blocks and `15–20%` rehabilitation capacity:** Cancel redundant status calls for the pilot team to protect `09:00–12:30` deep-work blocks, and ring-fence `15–20%` of sprint capacity (keeping total planned load below `80–85%`) strictly for mainline hotspot rehabilitation.
3. **Prove value on the `#1` forensic hotspot only:** Leave cold legacy files untouched; carve one narrow interface seam, pin current behaviour with `< 3 s` host characterisation tests, and convert one customer `#ifdef` cluster or tangled service boundary into clean data or contracts while continuing to ship customer features.
4. **Present Day-90 operational proof:** Show measurable drops in pull-request turnaround time, lab/CI wait queues, escaped defects, and onboarding hours — letting faster, calmer delivery sell Stage 2 across neighbouring streams.

---

## Synchronising diagnostics across the trilogy (90-day sequence)

Each book's 26-question diagnostic works standalone (all three scored `0–50`), yet architectural rehabilitation stalls immediately if commitments are still fabricated and teams run at `100%` load. Sequence multi-pillar recovery along the structural dependency order:

1. **Days 1–90 (Stabilise Load and Worth):** If *Firmitas* scores in the fractured/heroic range (`0–23 / 50`), stabilise **Firmitas Stage 1** (conditional estimates, trigger-dated risks, sub-85% slack) alongside **Utilitas Stage 1** (`0–16 / 50`: direct customer field visibility and weekly Cost of Delay) on one insulated pilot first.
2. **Days 91–180 (Layer Venustas Breathing Room):** Once delivery commitments hold and commercial gaps are priced honestly, layer **Venustas Stage 1** (`0–16 / 50`: `3-hour` daily maker blocks and `#1` hotspot extraction behind a host-compilable seam) while advancing *Firmitas* and *Utilitas* into Stage 2.
3. **Days 181+ (Compound all three pillars):** Advance all three pillars together into Stages 2–4 so delivery honesty, economic clarity, and enduring craft compound into one unified operating habit (Chapter 20).
