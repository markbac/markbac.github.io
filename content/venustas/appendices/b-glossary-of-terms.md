---
title: "Appendix B: Glossary of Terms"
---

# Appendix B: Glossary of Terms

This glossary defines the core architectural, physical-digital co-design, forensic, and socio-technical terms used normatively across Venustas.

---

## Accidental Complexity
Complexity introduced by our own structural choices, leaky interfaces, preprocessor forks, or tooling friction rather than inherent in the real-world engineering problem being solved (contrasted with *Essential Complexity*; after Frederick Brooks).

## Architecture Decision Record (`ADR`)
A concise, version-controlled Markdown note stored alongside source code capturing an architecturally significant choice, its context, the alternatives evaluated, and its honest long-term consequences (after Michael Nygard).

## Bus Factor (Truck Factor)
The minimum number of engineers whose sudden departure or unavailability would stall safe modification and diagnosis of a subsystem because critical invariants exist only in their private memory.

## Capability Primitive
An orthogonal, composable interface or validated policy structure (such as a heater duty-cycle curve, transport framing policy, or board sensor channel) that expresses product variation cleanly without forking domain source code.

## Characterisation Test
An automated test written against tangled legacy code to record and pin its *actual* current behaviour across inputs before refactoring behind a seam, ensuring structural cleanup preserves observable external behaviour (after Michael Feathers).

## Cognitive Load
The total amount of working memory an engineer or team must expend to understand, modify, test, and operate a subsystem safely; broken into *intrinsic* domain difficulty, *germane* problem-solving focus, and *extraneous* friction caused by poor boundaries or clumsy tooling.

## Conceptual Integrity
The quality whereby every interface, naming convention, fault contract, and state transition in a system reflects one coherent set of design principles rather than an uncoordinated patchwork of local compromises (after Frederick Brooks).

## Crash Tombstone
A compact, checksummed post-mortem diagnostic record written to retained static random-access memory (`SRAM`) or non-volatile flash during a watchdog, brown-out, or hard-fault event, preserving reset cause, program counter, build commit hash, supply-rail voltage, and recent state transitions.

## Deep Module
A component whose public interface is narrow, stable, and expressed in timeless domain invariants while encapsulating substantial implementation work, protocol framing, or hardware quirks inside (after John Ousterhout).

## Design for Manufacture and Test (`DFM` / `DFT`)
The co-engineering of Printed Circuit Boards (`PCBs`), enclosures, and factory firmware modes from early concept so units assemble without ambiguity, calibrate quickly on single-sided pogo fixtures, and prevent field wiring errors.

## Docs-as-Code
Storing architecture models, interface contracts, coding standards, and runbooks in plain text alongside source code in Git, reviewed in the same pull requests and verified automatically in continuous integration (`CI`).

## Dual Systems Thinking
The hallmark of mature technical leadership: simultaneously stewarding the technical system being built (interfaces, invariants, failure modes) and the human-organisational system building it (team boundaries, review psychology, incentives, and daily friction).

## Essential Complexity
The irreducible difficulty inherent in the physical and operational problem itself - such as electrochemical sensor drift, rail safety interlocks, intermittent cellular coverage, or regulatory cryptography.

## Fault-Containment Bulkhead
An explicit electrical, memory, timing, or queue boundary designed so a failure in a non-critical subsystem (such as cloud telemetry upload) cannot starve, corrupt, or reset a critical subsystem (such as local actuation or safety monitoring).

## Hardware Abstraction Layer (`HAL`)
A narrow boundary translating silicon-specific peripheral registers, interrupts, and Direct Memory Access (`DMA`) transfers into hardware-independent domain interfaces expressed in International System of Units (`SI`) physical quantities.

## Hotspot
A file or module identified empirically from version-control history where high change frequency intersects with high structural complexity or defect density - marking the highest-return target for progressive refactoring (after Adam Tornhill).

## Information Hiding
Decomposing a system so each module encapsulates a specific design secret that is likely to change (such as silicon vendor, serialisation wire format, or storage layout) behind an interface that remains unchanged when that secret evolves (after David Parnas).

## In-Team Architecture Review Board (`ARB`)
A collaborative architectural stewardship model in which reviewers are active, hands-on principals embedded inside delivery streams who co-author boundaries and trade-offs with the team rather than policing slide decks from an external committee.

## Maker's Schedule
A calendar discipline protecting continuous three-to-four-hour blocks of uninterrupted deep engineering focus free from status meetings and synchronous chat fragmentation (after Paul Graham and DeMarco & Lister).

## Poka-Yoke
Physical or logical mistake-proofing - such as keyed asymmetrical connectors, polarised PCB fiducials, or compile-time unit types - that makes incorrect assembly or invocation impossible rather than merely warned against.

## Seam
A boundary point in an existing codebase (via link-time substitution, function-pointer interface, or module header) where behaviour or dependencies can be redirected for host testing without editing the call site itself (after Michael Feathers).

## Shallow Module
A wrapper, pass-through class, or chatty interface whose surface area and setup burden are nearly as complex as its internal implementation, adding cognitive load without hiding meaningful secrets.

## Shelfware
Architecture documents, ninety-page Word coding manuals, or mandatory templates kept in detached shared folders that engineers ignore in daily work and update performatively only before compliance audits.

## Strategic vs Tactical Programming
The contrast between investing ten to twenty percent extra care on every change to keep interfaces deep and clean (*strategic*) versus merging the fastest local patch (`#ifdef`, global flag, polling workaround) to clear Friday's ticket (*tactical*; after John Ousterhout).

## Temporal Coupling
An empirical forensic signal from version-control logs showing that two or more separate files or repositories repeatedly change together in the same commits or defect fixes - exposing hidden architectural dependencies across nominal boundaries.

## Thinnest Viable Platform (`TVP`)
The smallest, sharpest set of shared build, continuous integration, observability, or HIL tooling needed to remove recurring friction for product streams, earning adoption by being the easiest path rather than an enforced bureaucracy (after Skelton & Pais).

## Venustas
The third pillar of Vitruvius's architectural triad (*De Architectura*, c. 25 BCE); in engineering, structural clarity, simplicity of interfaces, ease of understanding by all, and deliberate maintainability sustained across decades.
