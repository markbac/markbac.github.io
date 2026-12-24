---
title: "Chapter 13: Clear Writing, Living Models, and Friction-Free Standards"
---

# Chapter 13: Clear Writing, Living Models, and Friction-Free Standards

Muddy prose and muddy architecture share the exact same root: fuzzy thinking that nobody forced onto a clear page.

When an architect cannot describe what a subsystem owns, what it refuses to own, and how it fails in two crisp pages of plain English and one clean diagram, writing ten thousand lines of code will not magically clarify the design. Yet as Chapter 4 showed, traditional hundred-page design documents and heavy coding manuals almost always rot into ignored shelfware.

*Venustas* resolves that paradox with a single non-negotiable test for every document, diagram, and engineering standard:

> **Does this artefact genuinely help engineers day to day and reduce friction, while visibly improving quality and delivery?**

If yes, put it in version control right beside the code and automate its verification. If no, delete or simplify it until it passes the test.

---

## Living architecture models: C4, arc42, and Docs-as-Code

Nobody needs a `140-page` prose duplication of every function signature in Doxygen; the source code already knows its own function signatures, and never lies about them. What source code *cannot* explain on its own is **global intent, context boundaries, cross-repo data flow, and why rejected alternatives were ruled out.**

Capture those missing layers with a **compact Docs-as-Code spine** (`< 15 pages` for most subsystems) stored in `/docs` inside the repository, reviewed in the exact same pull requests as the code, and linted/rendered automatically in CI:

1. **Three-level C4 diagrams-as-code (`Mermaid` or `Structurizr DSL`):**
   - **Level 1 (System Context):** The product, external human operators/maintainers, physical assets monitored, and external enterprise/network systems.
   - **Level 2 (Containers / Physical-Digital Partitioning):** PCBs/MCUs, Linux/RTOS partitions, factory rig, mobile/NFC tool, cloud ingestion, and datastore boundaries - explicitly labelling every wire/bus protocol and `ICD` reference.
   - **Level 3 (Components - drawn *only* where non-obvious):** The five to eight deep modules inside firmware or a service showing strict dependency direction and task/interrupt boundaries. *(Skip Level 4 class diagrams completely; read the headers instead.)*
2. **Pragmatic `arc42` overview skeleton:** Keep sections crisp - quality/budget constraints (`RAM, flash, uA, latency`), cross-cutting rules (`units, error codes, security trust roots, crash tombstones`), key runtime fault scenarios, and deployment/provisioning topology.
3. **Immutable Architecture Decision Records (`ADRs`):** One page per significant choice; when constraints evolve in Year 4, mark `ADR-004` *Superseded by `ADR-019`* rather than erasing history, preserving institutional memory for newcomers (`Chapter 4`).

Below is the exact level of brevity that keeps a living C4 Level-2 container view and an ADR actively read inside Git rather than ignored in a wiki:

```mermaid
flowchart LR
    SENS["Point-Machine Sensors<br>(Hall / DC Clamp / NTC)"] -->|"Analogue + EXTI<br>ICD-HW-01"| MCU["SignalCore-V4 MCU<br>(Unified C Binary +<br>Signed CBOR Policy)"]
    MCU -->|"TLS 1.3 / CBOR v2<br>ICD-NET-02"| CLOUD["Cloud Ingest Service<br>(Python / PostgreSQL)"]
    RIG["Factory Pogo Rig<br>(32s Cal & Provision)"] -->|"SWD + UART<br>ICD-DFT-03"| MCU

    style SENS fill:#F1EFE8,stroke:#5F5E5A,color:#2C2C2A
    style MCU fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style CLOUD fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style RIG fill:#EEEDFE,stroke:#534AB7,color:#3C3489
```

```markdown
# ADR-014: Replace Customer #ifdef Flags with Signed CBOR Policy Block
- Date: 2026-04-12 | Status: Accepted | Deciders: Claire (FW), Tomas (Arch), H. Patel (HW)
- Context: 29 compile-time #ifdef flags yield 22 shipped binaries and 30-week operator adaptations.
- Decision: Express operator heater thresholds, intervals, and endpoints as a 48-byte CBOR policy
  block plus a detached 64-byte ECDSA P-256 signature, loaded at provisioning or OTA onto one unified image.
- Trade-Off: +4.2 KB flash for CBOR validator; rejects invalid configs deterministically at load time.
- Revisit If: A future operator requires distinct real-time DSP algorithms rather than threshold data.
```

---

## Friction-free coding standards and automated static analysis

Walk into a healthy *Venustas* pull request review, and you will see **zero** comments about brace placement, include order, naming case, or missing null checks.

Why? Because **if a machine can check a rule deterministically, a machine checks it in half a second before a human reviewer ever opens the diff.**

- **Zero-debate formatting:** Enforce `clang-format`, `ruff`, `rustfmt`, or `prettier` automatically on save and in CI. Pick one sensible configuration once and never spend another minute of human review energy on whitespace.
- **High-signal safety and reliability rules (`MISRA C:2025`, Barr Group Embedded C, `clang-tidy`, `cppcheck`):** Configure static analysis in CI at commit one (`zero warnings on mainline`), tuning out noisy false-positive pedantry and documenting any rare justified hardware-register deviation inline with a reviewed rationale comment. Engineers embrace `MISRA` and static analysers enthusiastically when fast local scripts catch signed/unsigned overflow bugs on their laptop in two seconds rather than dumping a `4,000-warning` PDF on their desk two weeks before certification.
- **Short, reasoned rules with stable IDs:** Express remaining semantic design rules (`e.g. "ISR-02: Never invoke blocking bus transfers inside an interrupt handler"`) in one sentence plus *one sentence explaining the physical failure it prevents*. Engineers follow rules whose physical *why* makes sense; they route around arbitrary decrees.

---

## Preserving human mental models when supervising AI-generated code

> **Canonical home (*Technical Craft*):** *Firmitas* (Chapter 18) owns AI governance and accountability, *Utilitas* (Chapter 9) owns lifecycle TCO pricing, and the companion [AI Engineering Playbook](../../ai-playbook/index.md) unites all three pillars. This section sets the craft gates that protect readability and module depth.

Where AI quietly threatens *Venustas* is **comprehension bloat**: an assistant happily emits `450` lines of defensive, repetitive, plausible-looking wrapper code where a thoughtful human engineer seeing the domain symmetry writes `65` crystal-clear lines. Merge twenty pull requests like that, and your codebase swells into an unfamiliar jungle that nobody on the team truly holds in their head.

Enforce three craft rules on every AI-assisted contribution:

1. **The human author owns every line intellectually.** *"The agent generated it"* is never an acceptable answer in a design or code review. If the submitting engineer cannot explain why every branch, timeout, and memory boundary exists, the pull request is not ready.
2. **Enforce strict module depth and line-count austerity.** Challenge generated pass-through abstractions ruthlessly; reward deleting unnecessary lines over generating volume.
3. **Never let AI bypass living architectural invariants.** Provide your repository's concise architectural rules, unit conventions, and coding standard directly in versioned agent context files (`e.g. AGENTS.md`), and gate every output through the exact same static analysis, runtime sanitisers, and behavioural test pyramid (`Chapter 11`):

```markdown
# AGENTS.md (Repository Invariants — Checked by Humans & CI)
- Physical units mandatory on all numeric identifiers (`_ma`, `_mv`, `_ms`, `_degc_x10`).
- ISR-02: Zero blocking bus calls or `malloc()` inside interrupts or domain C modules.
- MISRA deviations require inline `/* MISRA-DEV-NN: <hardware rationale> */` comment.
- Verification: Run `./scripts/host_test.sh` (ASan/UBSan, < 2 s) before opening any PR.
```

Clear artefacts stay clear only when the teams owning them are structured within human cognitive limits.
