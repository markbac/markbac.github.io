---
title: "Chapter 11: Requirements: From Intent to Testable Specification"
---

# Chapter 11: Requirements: From Intent to Testable Specification

Few sources of hidden programme risk cost more than the gap between what an operational environment actually requires and what an engineering team believes it has been asked to build.

Requirements failures rarely announce themselves on day one. They accumulate quietly inside plausible assumptions made by different engineers reading the same vague sentence, inside test cases written against a different mental model from the code, and inside hardware-firmware seams whose timing bounds were left implied. A specification gap found during system integration often means reworking boards, firmware, and tests that were built on the wrong assumption. Found after field deployment, it can also mean site visits, recalls, and recertification.

Done with rigour matched to product consequence, requirements engineering is the highest-return risk reduction investment in delivery. (Upstream market discovery, product strategy, and portfolio economics are examined in depth in *Utilitas*; this chapter establishes the specification discipline every programme needs to build on solid ground.)

---

## Direct sight of operational reality - and closing asymmetric gaps

In most organisations, requirements arrive mediated through commercial bids, product managers, or internal business sponsors. Business context - pricing, contractual boundaries, regulatory strategy - is essential, yet **the business is not the end user or field operator**.

When engineers never see how the product is installed, commissioned, operated, and maintained in the real world, specifications drift quietly away from operational truth. Worse, vague specifications trigger a predictable three-way divergence - **the asymmetric ambiguity gap**:

- **The customer reads ambiguity upward** toward broader capability, assuming edge cases, seamless workflows, and flexible configurations are naturally included.
- **The business reads ambiguity downward** toward the fastest and cheapest interpretation that satisfies the literal wording of the contract or business case.
- **Day-two operational needs fall through the middle**, because neither sales workshops nor high-level user requests naturally specify fault diagnostics, field commissioning under poor connectivity, safe firmware rollback, degraded-mode behaviour, or fleet observability.

Left unresolved at baseline, that three-way gap guarantees disputes at acceptance testing and painful retrofits in operation. Closing it requires two structural habits: giving engineers direct line of sight to real operational workflows (through structured joint reviews, site observation, and scenario walkthroughs), and explicitly specifying day-two operational, diagnostic, and lifecycle behaviours before baselining scope.

---

## Matching specification rigour to system consequence

Requirements rigour is not an ideological contest between agile user stories and formal systems engineering; it must match the **coupling, feedback speed, and failure consequence** of what is being built.

- **Low-consequence increment on a decoupled software service:** Where architecture is settled, deployment takes minutes, and rollback is trivial, a concise story backed by explicit acceptance criteria often suffices.
- **Multi-discipline or regulated product:** Where hardware revisions take months, firmware runs on constrained remote assets, and safety or regulatory obligations apply, informal stories leave lethal gaps across discipline boundaries.

The test is never which methodology label a team prefers. The test is whether two engineers and a test lead reading the specification independently will build and verify the exact same behaviour without inventing stakeholder policy on the fly.

---

## Seven properties of a buildable, testable requirement

Regardless of format, every sound requirement satisfies seven checks:

1. **Unambiguous:** Admits a single operational interpretation.
2. **Testable:** Carries an observable pass/fail verification condition with explicit tolerances, timing bounds, or state transitions. If you cannot state how you will prove it passes or fails, the requirement is unfinished.
3. **Singular:** States one obligation per identifier. Compound clauses (*"shall sample vibration, classify faults, and transmit encrypted alerts"*) hide partial compliance and muddle test failures.
4. **Attributed:** Names its authoritative source - contractual clause, operational hazard analysis, regulatory standard, or architectural constraint - so anyone proposing a change knows whose need is affected.
5. **Bounded:** States clearly what sits inside scope and what conditions or failure modes sit explicitly outside it.
6. **Level-appropriate:** Written at the abstraction level matching its verification stage (system behaviour verified at system integration; component register behaviour verified at unit or bench level) without prescribing premature implementation internals from above.
7. **Jointly agreed:** Signed off both by the stakeholder who owns the need (confirming it solves the right problem) and by the engineering lead who owns implementation (confirming it is feasible and testable as written).

### Purging catch-all escape words

The fastest audit of any specification is searching for words that smuggle unmade decisions downstream: *appropriate, adequate, suitable, as required, as necessary, all relevant, fast, user-friendly, seamless,* and *etc.* Every occurrence transfers a stakeholder trade-off onto an individual engineer working under schedule pressure, invisible to the programme record until integration or customer acceptance fails. Replace every escape word with a measurable bound or log an open specification action before baselining.

---

## The Requirement Breakdown Structure (RBS)

Multi-discipline programmes cannot govern hundreds of obligations as a flat backlog. A four-level **Requirement Breakdown Structure** links high-level intent cleanly to component verification:

```mermaid
flowchart TD
    L1["Level 1 - Contractual / Operational<br>Stakeholder or regulatory obligation<br>Example: Comply with BS EN 50125-3 / EN 50129 wayside safety profile"]
    L2["Level 2 - System<br>End-to-end system behaviour<br>Example: Detect axle-bearing thermal threshold breach within 500 ms"]
    L3["Level 3 - Subsystem / Discipline<br>Hardware, firmware or cloud allocation<br>Example: Sensor node samples dual thermistors at 20 Hz with CRC-16"]
    L4["Level 4 - Derived<br>Constraints from architectural choices<br>Example: Watchdog forces failsafe relay drop within 50 ms on bus stall"]

    V1["System Acceptance<br>Operational & compliance sign-off"]
    V2["System Integration Test<br>End-to-end rig verification"]
    V3["Subsystem / HIL Test<br>Discipline boundary verification"]
    V4["Focused Unit / Bench Test<br>Deterministic pass/fail check"]

    L1 -->|Decomposes| L2 -->|Decomposes| L3 -->|Decomposes| L4

    L4 -->|Verified by| V4
    L3 -->|Verified by| V3
    L2 -->|Verified by| V2
    L1 -->|Verified by| V1

    L1 -.-> V2
    L2 -.-> V3
    L3 -.-> V4

    style L1 fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style L2 fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style L3 fill:#EEEDFE,stroke:#534AB7,color:#3C3489
    style L4 fill:#FAEEDA,stroke:#BA7517,color:#633806

    style V1 fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style V2 fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style V3 fill:#EEEDFE,stroke:#534AB7,color:#3C3489
    style V4 fill:#FAEEDA,stroke:#BA7517,color:#633806
```
[[CAPTION:Figure]] Four levels of requirement, each with the test that verifies it.

- **Level 1 (Contractual / Operational):** High-level stakeholder needs and regulatory standards. Essential anchors, never directly codeable on their own.
- **Level 2 (System):** Black-box behaviours, performance bounds, and day-two operational capabilities of the integrated system.
- **Level 3 (Subsystem / Discipline):** Concrete allocations across electronics, mechanical packaging, embedded firmware, communications, and cloud services, anchored by explicit Interface Control Documents (ICDs).
- **Level 4 (Derived):** Requirements created by architectural decisions - memory budgets, bus watchdogs, cryptographic key rotation intervals, or thermal derating rules. Left unwritten, derived requirements stay locked inside one architect's head until another team violates them unknowingly.

---

## The traceability spine and the economic return on clarity

Maintaining bidirectional links across the RBS - from source obligation down to derived requirement and across to verification evidence - serves four practical functions:

- **Impact analysis on change:** When a requirement shifts, teams see immediately which interfaces, derived constraints, and test suites require rework instead of relying on memory.
- **Verification completeness:** Proves every requirement has an executable test and every test earns its keep against a real obligation.
- **Built-in regulatory assurance:** Generates audit traceability continuously during development rather than scrambling to reconstruct matrices before certification.
- **Institutional memory:** Preserves *why* a seemingly strict timing or safety constraint exists years after the original authors move on.

Cutting specification time at the start of a programme always looks fast in month one, because its cost is immediate while its return is the absence of month-six rework. Treat specification clarity not as administrative overhead, but as primary engineering risk control.
