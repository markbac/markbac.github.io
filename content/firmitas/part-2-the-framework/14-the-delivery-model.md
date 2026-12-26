---
title: "Chapter 14: The Delivery Model"
---

# Chapter 14: The Delivery Model

Nobody builds a house in two-week slices, starting with a quarter of the roof. Nobody should choose every paint colour before the foundations are dug, either. Some decisions have to come first and stay put. Others get better if you wait and see the light in the room. A good way of working knows the difference.

Most programmes inherit their delivery model by habit: either rigid sequential phase-gates inherited from legacy procurement, pure software-sprint agility applied blindly to hardware-firmware systems, or a heavyweight scaled framework bought to reassure senior management.

Familiar models fail when they mismatch the physics of the work. Pure sequential lifecycles demand complete upfront knowledge that does not exist and defer cross-discipline integration until rework is ruinously expensive. Pure sprint-by-sprint emergence ignores six-week PCB fabrication lead times, safety-case traceability, and system-level architectural coherence.

Firmitas resolves both failure modes through a **three-phase hybrid delivery shell**: **Structured Foundations** to establish alignment and retire early assumptions, an **Iterative Development Core** synchronised across discipline cadences, and **Rigorous Validation** that compiles continuous verification into operational and regulatory confidence.

---

## Why scaled-framework theatre fails

When multi-team programmes struggle with coordination, organisations frequently install commercial scaled-agile frameworks: synchronised big-room planning rituals, release trains, layers of proxy owners, and standardised velocity ceremonies across every discipline.

That machinery comforts distant executives because its calendar looks orderly. On the ground, it routinely fails engineering teams for three reasons:

1. **It treats symptoms of poor architecture with meeting overhead.** Packing eighty people into two-day dependency-mapping rituals accepts tight cross-team coupling as permanent instead of fixing the architectural seams and ICDs causing the collisions.
2. **It forces unnatural cadences onto physical disciplines.** Making electronics, mechanical, and compliance engineers force-fit work into uniform two-week software sprints generates artificial ticket slicing rather than real risk retirement.
3. **It divorces authority from technical understanding.** Adding layers of coordination roles between engineers and programme decision-makers slows escalation while obscuring honest conditional estimates behind aggregated story points.

Firmitas takes the opposite path: keep the **programme governance shell** lean and rigorous (clear phase gates, explicit interfaces, conditional estimates, trigger-dated risk registers), and let each engineering team choose the **local execution process** - Scrum, Kanban, structured milestone flow - that fits its discipline, reduces daily friction, and honours system guardrails.

---

## The Firmitas three-phase delivery shell

```mermaid
flowchart LR
    subgraph shell["The Firmitas Delivery Shell"]
        direction LR
        SF["Structured<br>Foundations<br>Alignment,<br>not certainty"]
        IDC["Iterative<br>Development<br>Core<br>Learning &<br>integration"]
        RV["Rigorous<br>Validation<br>Confidence,<br>not discovery"]

        SF -->|"Gate 1<br>Foundations<br>Complete"| IDC
        IDC -->|"Gate 2<br>Development<br>Complete"| RV
        RV -->|"Gate 3<br>Release<br>Readiness"| OUT["Operational<br>Deployment"]

        SF -.->|"Continuous<br>feedback"| IDC
        IDC -.->|"Continuous<br>V&V"| RV
        RV -.->|"Risk<br>learning"| IDC
    end

    style SF fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style IDC fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style RV fill:#EEEDFE,stroke:#534AB7,color:#3C3489
    style OUT fill:#F1EFE8,stroke:#5F5E5A,color:#2C2C2A
```
[[CAPTION:Figure]] The three phases of the delivery shell, and the gates between them.

Each phase establishes the structural conditions for the next, while verification, risk retirement, and operational feedback run continuously across all three.

---

## Phase 1: Structured foundations

Structured Foundations is **not** big design up front; it is the minimum disciplined investment required to make iterative engineering productive rather than chaotic. Its purpose is **alignment, not false certainty**.

### Six deliverables of Structured Foundations

1. **System-level requirements and initial RBS (Chapter 11):** Clear enough to anchor architecture, expose day-two operational needs, and decompose high-risk subsystems without smuggling stakeholder policy into catch-all prose.
2. **Load-bearing architecture and ICDs (Chapter 13):** Subsystem boundaries, cross-discipline interface contracts, and failure-isolation seams recorded in initial ADRs.
3. **Targeted spikes on high-risk assumptions:** Bench prototypes, supplier library evaluations, and critical timing or power checks run *before* committing full build teams around unverified claims.
4. **Live risk and issues registers (Chapter 10):** Populated with specific descriptions, estimate links, single owners, and hard trigger dates.
5. **Conditional three-point estimate and honest plan (Chapter 9):** Sized by those doing the work, with commercial target gaps surfaced openly for Gate 1 decision.
6. **Early operations and manufacturing input:** Testability, factory serialisation, field diagnostics, and deployment constraints shaped before hardware layouts freeze.

**Gate 1 (Foundations Complete) exit rule:** Do not enter full-scale build until system requirements, cross-discipline ICDs, high-risk spikes, live registers, and an accepted conditional baseline are in place. Rushing past Gate 1 does not save calendar weeks; it imports foundational guesswork into peak burn rate.

---

## Phase 2: The iterative development core

Once structural boundaries and interfaces are clear, teams build the system iteratively. In Firmitas, an iteration's primary output is **verified learning and retired risk**, demonstrated through working vertical slices integrated across real boundaries.

### Synchronising hardware, firmware, and software cadences

Hardware, firmware, and cloud software move on fundamentally different physical clocks. Instead of forcing one artificial sprint length on everyone, Firmitas synchronises disciplines around **progressive physical and interface integration points**:

```mermaid
flowchart TD
    subgraph hw["Hardware stream - 8-12 week cycles"]
        H1["Design spike &<br>dev kit selection"] --> H2["PCB v0.1<br>Prototype"]
        H2 --> H3["PCB v1.0<br>Engineering sample"]
        H3 --> H4["PCB v2.0<br>Validation build"]
    end

    subgraph fw["Firmware stream - 2-4 week cycles"]
        F1["Spike on simulator"] --> F2["Core drivers<br>on dev kit"]
        F2 --> F3["Feature development<br>on v0.1 HW"]
        F3 --> F4["Full feature set<br>on v1.0 HW"]
    end

    subgraph sw["Software stream - 1-2 week cycles"]
        S1["API design<br>and stubs"] --> S2["Core services"]
        S2 --> S3["Integration with<br>firmware interface"]
        S3 --> S4["Full integration"]
    end

    H1 -.->|"Interface constraints"| F1
    H1 -->|"Dev kit"| F2
    F2 -.->|"Stable firmware API"| S2
    H2 -->|"v0.1 prototype HW"| F3
    F3 -->|"Integrated firmware"| S3
    H3 -->|"v1.0 engineering sample"| F4
    F4 -->|"System-ready firmware"| S4
    H4 -->|"v2.0 validation HW"| INT

    F2 --> INT1["Early integration<br>Dev kit + services"]
    F3 --> INT2["Mid integration<br>v0.1 system slice"]
    F4 --> INT3["Late integration<br>v1.0 full system"]

    S2 --> INT1
    S3 --> INT2
    S4 --> INT3

    INT1 --> INT2 --> INT3 --> INT["System validation<br>and acceptance"]

    style hw fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style fw fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style sw fill:#EEEDFE,stroke:#534AB7,color:#3C3489

    style INT1 fill:#F1EFE8,stroke:#5F5E5A,color:#2C2C2A
    style INT2 fill:#F1EFE8,stroke:#5F5E5A,color:#2C2C2A
    style INT3 fill:#F1EFE8,stroke:#5F5E5A,color:#2C2C2A
    style INT fill:#FAEEDA,stroke:#BA7517,color:#412402
```
[[CAPTION:Figure]] Each discipline works at its own pace, and they meet at planned integration points.

- **Natural stream cadences:** Electronics progresses through schematic, layout, prototype, and engineering sample builds; firmware moves from host emulators and dev kits onto prototype silicon; software iterates rapidly against versioned APIs and emulators.
- **Event-driven integration checkpoints:** Integration happens the week early dev kits or v0.1 boards land on the bench - testing real register maps, real power rails, and real payloads early enough to catch PCB or protocol faults before v1.0 spin.
- **Cross-boundary Definition of Done:** Neither a firmware driver nor a cloud ingestion service is *done* because isolated unit tests pass. Work is done when verified across its active integration boundary and reflected in living ICDs and traceability links.

**Gate 2 (Development Complete) exit rule:** Planned capabilities are implemented and integrated across all discipline boundaries, major technical risks are retired or bounded, living documentation is current, and representative acceptance checks pass prior to formal validation entry.

---

## Phase 3: Rigorous validation

Rigorous Validation is **confidence-building, not late defect discovery**. Because automated unit, hardware-in-the-loop, and progressive integration tests have run continuously through Phase 2, Phase 3 proves formal system-level fitness under representative operational and environmental stress.

Phase 3 compiles four deliverables for **Gate 3 (Release Readiness)**:

1. **System-level verification and environmental qualification evidence** against all baselined requirements.
2. **Complete regulatory and safety assurance records** compiled directly from the continuous traceability spine rather than reconstructed in pre-audit panic.
3. **Operational readiness confirmation** signed off by the operations, manufacturing, and support teams who will run the product in the field (diagnostics, deployment tooling, rollback, runbooks).
4. **Explicit residual risk statement** documenting any remaining bounded risks and their post-launch triggers, formally accepted by executive authority.

---

## Gates that can actually say pause

A phase gate that passes 100 percent of submissions on calendar schedule is theatre. Gates 1, 2, and 3 exist to verify evidence before burning irreversible capital - such as PCB tooling, certification test-house slots, or fleet rollout. When evidence falls short, pausing or staging scope at the gate is governance succeeding, not failing.

The process is the same at all three gates. Every "not yet" leads to a named decision rather than a quiet pass:

```bpmnt
pool Gate review
  lanes Delivery team, Gate board, Executive sponsor
  lane Delivery team
  start Phase work complete
  task Assemble gate evidence
  lane Gate board
  task Check evidence against exit criteria
  xor Criteria met?
    yes:
      task Record decision and residual risks
    not yet:
      lane Executive sponsor
      xor What does the gap need?
        more evidence:
          task Pause and fund the missing work
          -> Assemble gate evidence
        less scope:
          task Stage the scope and re-baseline
          -> Record decision and residual risks
        no viable path:
          task Stop and release the capacity
          end Programme stopped
  lane Executive sponsor
  task Release funds for the next phase
  end Next phase starts
```
[[CAPTION:Figure]] A phase gate that can say pause: who checks, who decides, and where each answer leads.

---

## The continuous traceability spine

Running cleanly through all three phases is a bidirectional **traceability spine** maintained as a normal engineering artefact:

```mermaid
flowchart TB
    CN["Operational need<br>Outcome and value"]
    SR["System requirements<br>Observable behaviour"]
    CR["Subsystem requirements<br>Allocated interfaces & bounds"]
    DI["Design intent<br>ADRs & ICDs"]
    BC["Built capability<br>Hardware, firmware & software"]
    TE["Verification evidence<br>Automated & bench proof"]

    CN -->|"Requirements engineering"| SR
    SR -->|"Decomposition"| CR
    CR -->|"Architecture decisions"| DI
    DI -->|"Implementation"| BC
    BC -->|"Verification"| TE

    TE -->|"Verifies"| CR
    TE -->|"Confirms"| SR
    TE -->|"Validates"| CN

    TE -->|"Challenges assumptions"| DI
    BC -->|"Reveals constraints"| DI

    style CN fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style SR fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style CR fill:#EEEDFE,stroke:#534AB7,color:#3C3489
    style DI fill:#FAEEDA,stroke:#BA7517,color:#412402
    style BC fill:#F1EFE8,stroke:#5F5E5A,color:#2C2C2A
    style TE fill:#EAF3DE,stroke:#3B6D11,color:#173404
```
[[CAPTION:Figure]] The traceability spine, from operational need to evidence.

Maintaining this spine continuously eliminates pre-audit archaeology, makes change impact immediate, and ensures every engineering team sees how its daily decisions serve the operational outcome.
