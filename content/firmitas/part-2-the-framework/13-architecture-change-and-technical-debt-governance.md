---
title: "Chapter 13: Architecture, Change, and Technical Debt Governance"
---

# Chapter 13: Architecture, Change, and Technical Debt Governance

In a house, you can move a sofa this afternoon and a wall next month. Moving the drains means digging up the floor. A good builder knows which is which before pouring the concrete, and spends the planning time there.

Many organisations treat architecture as an early project phase that hands over diagrams, technical debt as an informal engineering complaint, and change control as administrative gatekeeping. Separating those three concerns hides the fact that they govern the exact same thing: **how safely and economically a system can absorb change over time**.

Architecture is delivery infrastructure. Every structural boundary, interface contract, and deferred shortcut determines how much teams must coordinate, where hidden risk accumulates, and whether a mid-programme change takes two days or six weeks. (*Venustas* explores technical elegance and cross-discipline design craft in depth; this chapter establishes the governance mechanisms programme leadership needs to keep architecture, technical debt, and change under deliberate control.)

---

## Architecture as delivery infrastructure and risk distribution

Every significant architectural choice encodes operational behaviour across the organisation building it:

- **Coupling dictates coordination cost.** Tightly coupled subsystems force teams to synchronise schedules, turning local modifications into multi-team negotiations. Clean boundaries let teams move at their natural pace.
- **Undefined interfaces breed hidden contracts.** The kitchen fitter assumes that the electrician will move the sockets, and the electrician assumes the opposite. Nobody finds out until the units are on the wall. In engineering, where a hardware-firmware or firmware-cloud seam lacks an explicit Interface Control Document (ICD), each side codes against plausible private assumptions that collide late at integration.
- **Boundaries distribute or concentrate risk.** Placing a high-uncertainty third-party stack or novel sensor behind a narrow, well-defined abstraction buys programme optionality: if bench verification fails, replacement stays contained behind the interface rather than rippling across tested modules.

When a team appears slow, leadership's instinct is often to question work ethic or add process. Frequently the team is simply paying the daily tax of an entangled architecture that makes every small change hazardous.

---

## Evolutionary architecture, ADRs, and living design

Engineering programmes routinely fail at both extremes of architectural timing: rigid big-design-up-front (freezing detailed assumptions before operational evidence exists) and unguided emergent design (letting sprint-by-sprint local shortcuts calcify into an unmaintainable tangle).

Firmitas practises **evolutionary architecture**: establishing load-bearing structural boundaries, discipline interfaces, and risk-isolation seams deliberately during Structured Foundations, then evolving them explicitly as bench and operational evidence matures.

Two lightweight practices keep evolutionary architecture coherent without bureaucratic delay:

### Architecture Decision Records (ADRs)

When the *why* behind a structural choice vanishes, future engineers face an unexamined constraint they neither trust nor dare alter safely. An ADR (template in Appendix C) is a concise, version-controlled record written at the moment of decision answering five questions:

1. **What was decided?**
2. **What context and constraints forced the choice?**
3. **Which alternatives were evaluated and rejected?**
4. **What trade-offs were accepted** (what gets easier, and what gets harder)?
5. **What consequences follow, and what new evidence should trigger revisiting this decision?**

Writing an ADR takes twenty minutes; reconstructing lost rationale during a month-twelve redesign costs weeks.

### Living design where the work lives

Upfront design binders stored on corporate intranets drift from reality within weeks of first build. Living design keeps C4 structural views, versioned ICDs, and ADRs inside the same version-control repositories as the source code and hardware design files, updated in the same pull requests and reviewed by the engineers doing the work. If an interface document cannot be updated alongside the change that alters it, it rapidly turns into archaeology.

---

## Governing technical debt as an explicit liability

Every constrained programme makes compromises: a simplified driver shipped for early rig bring-up, a manual calibration step deferred past initial pilot, or an inherited legacy module wrapped rather than rewritten. Compromises are normal; **unacknowledged compromises** are destructive.

Ward Cunningham's debt metaphor holds only when its terms are stated openly. Financial debt carries a known principal, an interest rate, and a repayment schedule. Most engineering debt is incurred silently, carrying unmeasured compounding interest in slower velocity and fragile releases.

Firmitas separates debt into two governance states:

- **Deliberate debt:** A conscious, bounded trade-off taken for a clear delivery reason, logged in the Technical Debt Register (Appendix C).
- **Accidental debt:** Unrecorded shortcuts, skipped edge-case handling, and structural drift accumulated under schedule pressure. Accidental debt is prevented through clear Definitions of Done, peer review, and protected slack - and surfaced periodically through targeted architectural health checks.

### Four conditions for legitimate deliberate debt

Deliberate debt is legitimate **only** when all four conditions hold simultaneously:

1. **Bounded scope:** Chosen explicitly before the shortcut is merged, and isolated behind a clean interface so it cannot leak into adjacent subsystems.
2. **Priced carrying cost:** Logged with its principal (remediation effort) and ongoing interest (daily friction or operational constraint).
3. **Scheduled repayment trigger:** Assigned a concrete milestone, volume threshold, or phase gate, with remediation capacity reserved in the plan. A three-year backlog of "tracked" debt items that never receive remediation capacity is not managed debt; it is deferred failure dressed in tidy administration.
4. **Joint sign-off:** Accepted by both the technical lead and the programme or commercial owner who benefits from the short-term acceleration. An engineer who silently absorbs long-term maintenance debt to hit a milestone makes a financial commitment on the business's behalf without its consent.

### Matching response to debt category

| Category | Mechanism | Governance response |
| :--- | :--- | :--- |
| **Strategic debt** | Planned shortcut to prove capability or hit an early validation learning gate | Legitimate when bounded; schedule explicit remediation post-gate |
| **Tactical debt** | Minor local compromise under near-term constraint | Track team-locally; clear within 1–2 iterations using protected time slack |
| **Systemic debt** | Compounding cross-component coupling, timing exhaustion, or security decay | Escalate to programme risk register; fund dedicated architectural remediation |
| **Inherited debt** | Undocumented fragility in legacy platforms adopted at kick-off | Audit during Structured Foundations; price remediation explicitly into baseline |

[[CAPTION:Table]] Technical debt categories and required Firmitas governance responses.

---

## Controlling change without thrash

Change in complex engineering is inevitable as ambiguous requirements meet physical hardware and real operational environments. Programmes do not fail because change occurs; they fail through **thrash** - consuming delivery capacity in unassessed, cascading rework while holding the original deadline fixed.

Firmitas routes three classes of change through proportionate governance:

- **Learning-driven change** (a rig test disproves a timing assumption or exposes an ICD gap): Expected proof that feedback loops work. Update the affected requirement, record an ADR if structural, and check whether local slack absorbs the adjustment or an issue entry is required.
- **Scope change** (adding, altering, or removing contracted or baselined capability): Never absorb scope changes silently. Evaluate every request against four explicit checks before acceptance: *impact on three-point estimate, impact on risk register, impact on baselined architecture, and commercial or contractual adjustment*.
- **Architectural change** (altering cross-team boundaries, shared protocols, power/memory budgets, or safety partitioning): Requires consultation with every affected discipline lead, an updated ADR and ICD, and baseline impact sign-off.

```mermaid
flowchart LR
    C{"What kind of<br>change is it?"} -->|"We learned something"| L["Update the requirement<br>ADR if structural"]
    C -->|"Scope moves"| S["Check estimate, risk,<br>architecture and contract"]
    C -->|"A boundary moves"| A["Consult every discipline<br>Update ADR and ICD"]
    L --> Q{"Does local slack<br>absorb it?"}
    Q -->|Yes| D["Carry on"]
    Q -->|No| I["Open an issue"]
    S --> N{"Worth its cost<br>in this release?"}
    N -->|Yes| B["Re-baseline and accept"]
    N -->|No| R["Offer Release 1.1"]
    A --> B

    style C fill:#FAEEDA,stroke:#854F0B,color:#633806
    style L fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style S fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style A fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style D fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style B fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style R fill:#F1EFE8,stroke:#5F5E5A,color:#2C2C2A
    style I fill:#FCEBEB,stroke:#A32D2D,color:#791F1F
```
[[CAPTION:Figure]] Three classes of change and the route each one takes.

### The discipline of saying no

Healthy change governance includes declining changes whose coordination and regression cost exceeds their operational value - especially late in validation. A governance layer that cannot say *not in this release* to non-essential stakeholder requests forces its delivery teams into perpetual thrash. Saying *yes, in Release 1.1 under a clean baseline* protects both the current commitment and the integrity of the product.
