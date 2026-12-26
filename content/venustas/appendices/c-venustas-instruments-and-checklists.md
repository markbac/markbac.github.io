---
title: "Appendix C: Venustas Instruments and Checklists"
---

# Appendix C: Venustas Instruments and Checklists

All seven checklists and canvases in this appendix are designed to live as plain-text Markdown inside engineering repositories. Each instrument earns its keep only where it reduces daily ambiguity and prevents expensive cross-discipline rework; delete any field that adds ceremony without improving design clarity.

*(Companion repository templates are also maintained in the [Templates](../../templates/index.md) section of the companion site.)*

---

## 1. Deep-Module Interface and Secret-Hiding Review Checklist (`Chapter 6`)

Run in fifteen minutes before freezing a new subsystem header, Hardware Abstraction Layer (`HAL`), or internal service contract.

```markdown
# Boundary Review: [Module / Interface Name]
Date: YYYY-MM-DD | Author & In-Team Steward: [Names]

## 1. The Secret Hidden (Parnas Check)
- What changeable design secret does this module hide from every caller?
  (e.g. ADC silicon vendor, flash wear-levelling layout, CBOR wire framing, SQL schema)
- If we swap that secret in Year 3, how many caller files must recompile or edit? [Target: 0]

## 2. Depth vs Shallowness (Ousterhout Check)
- Public function / endpoint count: [Count - challenge anything > 6-8 entry points]
- Does any public type leak internal register structs, vendor SDK headers, or ORM entities? [ ] No
- Are callers forced into temporal setup choreography ("call init_a before cfg_b")? [ ] No

## 3. Explicit Physical & Failure Invariants
- Physical units explicit in names/types (`_mv`, `_ma`, `_ms`, `_degc_x10`)? [ ] Yes
- Ownership, lifetime, and concurrency/ISR-safety stated in <= 10 lines? [ ] Yes
- Every error code maps to a distinct caller recovery action (no vague `ERR_GENERIC`)? [ ] Yes

## 4. Monday-Morning Stranger Test
- Can a mid-level engineer unfamiliar with the internals use this header safely in 30 minutes
  without reading the `.c` / `.py` implementation file? [ ] Yes
```

---

## 2. Hardware-Firmware-Mechanical Co-Design and DFT Freeze Checklist (`Chapters 7 & 8`)

Co-signed jointly by Electronics, Mechanical, Firmware, and Manufacturing leads *before* Printed Circuit Board (`PCB`) layout release and enclosure tooling commit.

```markdown
# Cross-Discipline Co-Design Freeze: [Board / Assembly Rev]
Date: YYYY-MM-DD | Sign-offs: EE [ ]  Mech [ ]  FW [ ]  Mfg/Test [ ]

## Pinout, Interrupts & Power-Tree Hooks
- [ ] Pin-mux table generated from shared machine-readable source (`YAML/CSV`), not manual PDF copy.
- [ ] Critical fault/wake signals routed to true hardware interrupt-capable pins (never polled expanders).
- [ ] Firmware-readable 3-to-4-bit resistor revision strap (`HW_REV[3:0]`) present on spare ADC/GPIO pins.
- [ ] Software-controllable load switches/reset lines fitted on cellular modem, external flash, and sensor buses.
- [ ] Early power-fail comparator interrupt gives >= 10 ms hold-up before MCU brown-out reset (`BOR`).

## Thermal, RF & Enclosure Reality
- [ ] Duty-cycled firmware load profile tested against enclosure thermal dissipation and condensation path.
- [ ] Antenna ground-plane and cable-routing keep-out zones locked in 3D MCAD/ECAD exchange.
- [ ] Field connectors asymmetrical/keyed (*poka-yoke*); captive fasteners operable in wet gloves (< 10 min swap).

## Design for Manufacture, Calibration & Debug (`DFM / DFT`)
- [ ] All end-of-line pogo test pads on single PCB side (>= 1.0 mm diameter, >= 2.54 mm pitch) with 3 fiducials.
- [ ] SWD/JTAG + dedicated high-speed `SWO/UART` diagnostic pads accessible on bench without unbolting heatsinks.
- [ ] Factory self-test & sensor-calibration command frame verified < 45 seconds total fixture cycle time.
```

---

## 3. Variant-to-Primitive Architecture Canvas (`Chapter 9`)

Use whenever sales, regional compliance, or component substitutions threaten to introduce `#ifdef` forks or customer branches.

```markdown
# Variant Decomposition Canvas: [Product Family]

| Requested Customer / Regional Difference | Bad Fork Temptation (`#ifdef` / Branch) | Orthogonal Capability Primitive or Policy Schema | Binding Time (Compile HAL / Factory OTP / Signed Field Policy) |
| :--- | :--- | :--- | :--- |
| e.g. French vs Nordic heater duty-cycle rules | `#ifdef CUST_OP2_HEATER` in `control.c` | `heater_policy_t` curve table (`cut_in_degc_x10`, `max_duty_pct`) | Signed CBOR policy profile (field-updatable) |
| e.g. Substitute TI ADC for Microchip ADC | `#ifdef HW_REV_C_ADC` inside `motor_fft.c` | `current_sensor_hal` (`read_window_ma()`) selected via `HW_REV` strap | Boot-time driver table inside single unified binary |
| e.g. Optional security syslog forwarding | Separate customer Git branch | `audit_sink_iface` capability plugin (`null_sink` vs `tls_syslog_sink`) | Provisioned capability manifest |
```

---

## 4. New Technology Lifecycle Proof Gate (`Chapter 9`)

Mandatory one-page gate attached to an Architecture Decision Record (`ADR`) before introducing any new programming language, runtime framework, database, or major third-party dependency.

```markdown
# Lifecycle Proof Gate (ADR-XXXX): [Proposed Technology]

Condition 1 - Proven Active Problem:
- Which measured production, safety, or velocity bottleneck in our current stack cannot be solved cleanly
  with our existing proven tools? [Cite defect, memory, timing, or forensic hotspot data]

Condition 2 - Bounded Production-Representative Spike:
- Results from a 2-to-4-week spike on real target constraints (flash/RAM footprint, debugger/RTOS support,
  deterministic build reproducibility, supply-chain licence & CVE posture): [Summary]

Condition 3 - Lower Multi-Year Total Lifecycle Cost:
- Migration, dual-stack coexistence, CI toolchain maintenance, and 5-year hiring/training cost vs status quo:
  [Net reduction demonstrated? YES / NO - if NO, reject proposal]
```

---

## 5. Legacy Hotspot, Seam, and Characterisation Rehabilitation Plan (`Chapters 10 & 17`)

Targets refactoring strictly where empirical version-control churn meets defect pain - never via a feature-freezing "Big Rewrite".

```markdown
# Hotspot Rehabilitation Plan: [Target File / Subsystem]
Baseline Date: YYYY-MM-DD | Steward: [Name]

1. Forensic Evidence (12-Month Git & Defect Log):
   - Commits in last 12 months: [N] | Lines of code: [LOC] | Bus Factor: [Active knowledgeable authors]
   - Temporal coupling partners (files changing in >= 30% of same commits): [Files]
   - Escaped field/HIL defects traced here in last 12 months: [Count]

2. Seam & Characterisation Pinning (Week 1-2):
   - Link-time / interface seam introduced at: [Header / Boundary]
   - Host off-target characterisation test suite capturing current behaviour (`< 2 s` execution): [Target cases]

3. Strangler Extraction Steps on Mainline (15-20% Sprint Capacity):
   - Step 1: [e.g. Extract pure state-table logic from hardware ISR calls; verify 100% characterisation match]
   - Step 2: [e.g. Replace 9 `#ifdef` flags with validated `policy_cfg_t` struct]
   - Step 3: [e.g. Pair mid-level engineer as co-author/reviewer to raise Bus Factor from 1 to 3]

4. Exit Criteria:
   - Host test runtime < [2 s] | `#ifdef` count = [0] | Bus Factor >= [3] | Escaped regressions = [0]
```

---

## 6. Friction-Free Standard and AI Comprehension Litmus Checklist (`Chapter 13`)

Apply before publishing any coding rule, template, or AI-assisted pull request.

```markdown
# Standard & Code Hygiene Litmus Check

## Part A - Before Adding or Keeping Any Engineering Standard / Rule:
- [ ] Can a linter, formatter, schema validator, or CI script enforce this rule automatically in < 10 seconds?
      (If yes, automate it and delete the prose nagging.)
- [ ] Does this rule measurably reduce day-to-day cognitive friction for working engineers while improving
      safety, quality, or delivery? (If no, archive it.)
- [ ] Does the standard live in Git Markdown alongside code with a clear exception/deviation path?

## Part B - AI-Assisted Pull Request Comprehension Gate:
- [ ] Line-count austerity: no speculative wrapper classes, redundant docstrings restating variable names,
      or copy-pasted boilerplate where a 20-line table-driven function suffices.
- [ ] Human authorship accountability: can the submitting engineer explain every edge case, concurrency lock,
      unit conversion, and failure mode on a blank whiteboard without prompting the model?
```

---

## 7. Standalone Venustas Craft and Coherence Diagnostic Scorecard (`Chapter 18`)

Score strictly from observed repositories, schematics, CI logs, field returns, and calendars over the past ninety days (`2 = Systemic`, `1 = Partial pockets`, `0 = Absent/Decaying`).

| # | Observable Craft & Coherence Property | Score (`0/1/2`) | Concrete Evidence Cited |
| :--- | :--- | :---: | :--- |
| **Q1** | New mid-level engineer understands core module invariants in `<= 1 h` solo | | |
| **Q2** | Narrow interfaces hide silicon/schema secrets with explicit `SI` units | | |
| **Q3** | Variants driven via `HAL` + policy data (`0` domain `#ifdef` forks) | | |
| **Q4** | Coherence stewarded by active, hands-on **in-team ARB** practitioners | | |
| **Q5** | New tech gated by 3-condition empirical lifecycle cost proof | | |
| **Q6** | EE, Mech, FW & Mfg co-sign pinout, thermal, and RF budgets pre-freeze | | |
| **Q7** | PCBs carry `HW_REV` straps, peripheral power resets, early `BOR`, and `SWO` pads | | |
| **Q8** | Deterministic embedded memory/state machines + CI flash/RAM/stack gates | | |
| **Q9** | Versioned, backward-compatible wire schemas across multi-year fleets | | |
| **Q10** | Keyed *poka-yoke* `DFM/DFT` (< 45s factory test; < 10m gloved swap) | | |
| **Q11** | Periodic `Git` hotspot, temporal-coupling, and bus-factor forensics | | |
| **Q12** | `>= 75%` domain/protocol logic runs on host laptop in `< 5 seconds` | | |
| **Q13** | Automated virtual-target `ICD` checks on PR + nightly `HIL` fault injection | | |
| **Q14** | Tests verify public behavioural contracts via fakes, not brittle internal mocks | | |
| **Q15** | Persistent **Crash Tombstones** + boundary health counters (`low NFF`) | | |
| **Q16** | C4-in-Git diagrams, concise `arc42`, and `ADRs` built & linted in CI | | |
| **Q17** | `100%` formatting & mechanical lint automated pre-review | | |
| **Q18** | Engineers value standards because they reduce daily friction | | |
| **Q19** | AI-assisted code held to line austerity and full human invariant mastery | | |
| **Q20** | Legacy rehabilitated progressively via mainline seams, never Big Rewrites | | |
| **Q21** | Team/repo boundaries aligned to modular seams within human cognitive load | | |
| **Q22** | Distributed sites hold peer end-to-end subsystem ownership | | |
| **Q23** | Shared platforms (`TVP`) earn voluntary adoption via speed and low friction | | |
| **Q24** | Seniors mentor via collaborative critiques & rotating `ADRs` (`Bus Factor >= 3`) | | |
| **Q25** | Engineers have `3–4 h` daily meeting-free maker blocks on real calendars | | |
| **Total** | **Band (`0–16` Freezing \| `17–25` Good in places \| `26–33` Holding together \| `34–50` Built to last)** | **`/ 50`** | |
| **Q26** | *(Unscored Mirror)* Did my last module/standard leave Year-5 maintainers a plainer, simpler boundary? | — | |

[[CAPTION:Table]] Standalone twenty-five-question Venustas Diagnostic scorecard.
