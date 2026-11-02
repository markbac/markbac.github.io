---
title: "Appendix D: Lifecycle and Longevity Profiles"
---

# Appendix D: Lifecycle and Longevity Profiles

The twelve philosophical principles of Venustas hold across every engineering domain, yet the weight of architectural ceremony, hardware margin, and backwards-compatibility discipline must match the intended service life of the system. Applying twenty-five-year railway signalling rigour to a six-month proof-of-value trial wastes time; applying startup prototype shortcuts to sealed wayside infrastructure creates a decade-long maintenance disaster.

Use the three longevity profiles below to calibrate Venustas instruments proportionally.

---

## Profile 1: Exploratory and short-horizon systems (`< 2 years` expected life)

*Typical context:* Discovery field pilots, internal research instruments, bounded Expected Value of Information (`EVI`) spikes, or disposable migration bridges with explicit retirement dates.

- **Module boundaries (`Ch 6`):** Keep modules plain and shallow-wrapper-free, with one critical seam separating domain logic from off-the-shelf evaluation boards (`COTS`) or cloud services so anything worth keeping can be extracted cleanly if the trial succeeds.
- **Physical-digital co-design (`Ch 7 & 8`):** Favour modular development kits, generous enclosure volume, standard industrial DIN-rail or bench connectors, and over-provisioned flash/RAM rather than custom miniaturised PCBs.
- **Variants (`Ch 9`):** Zero variant branching; build for a single lead-customer operating environment.
- **Verification & diagnostics (`Ch 11 & 12`):** Fast host unit tests on core maths/parsing plus verbose local SD-card or serial logging; skip full automated Hardware-in-the-Loop (`HIL`) environmental rigs unless testing a physical safety hazard.
- **Living documentation (`Ch 13`):** A clear `README.md`, one C4 Context/Container diagram in Mermaid, and two or three short Architecture Decision Records (`ADRs`) recording what was learned.
- **Mandatory transition rule:** An exploratory build **never** becomes a commercial fleet baseline by renaming its repository. Graduating to Profile 2 requires passing the Cross-Discipline Co-Design Freeze Checklist (Appendix C.2).

---

## Profile 2: Commercial multi-variant product lines (`5–10 years` service life)

*Typical context:* Connected industrial sensors, fleet telematics, commercial building controllers, laboratory equipment, and multi-tenant SaaS + edge platforms serving dozens of enterprise customers.

- **Module boundaries (`Ch 6`):** Strict deep modules hiding silicon, modem, and database secrets behind International System of Units (`SI`) physical contracts. Zero vendor SDK headers leaked above the Hardware Abstraction Layer (`HAL`).
- **Physical-digital co-design (`Ch 7 & 8`):** Full EE/Mech/FW/Mfg co-sign before Rev A layout; firmware-readable `HW_REV` resistor straps to absorb mid-life component substitutions inside a single unified binary; single-sided pogo `DFT` pads (`< 45 s` factory test).
- **Variants (`Ch 9`):** Zero `#ifdef` customer forks in domain code. Express regional and customer diversity through orthogonal capability primitives and signed, field-updatable Concise Binary Object Representation (`CBOR`) policy profiles.
- **Verification & diagnostics (`Ch 11 & 12`):** `>= 75%` of domain and protocol code running on developer laptops in `< 5 s`, PR-gated virtual-target contract tests, nightly automated `HIL` regression, persistent **Crash Tombstones**, and dual-bank `A/B` atomic firmware rollback.
- **Forensics & team stewardship (`Ch 10, 14–16`):** Quarterly Git hotspot + temporal-coupling audits, `15–20%` continuous mainline capacity reserved for hotspot rehabilitation, in-team `ARB` stewardship, `Bus Factor >= 3` on core subsystems, and protected `3–4 h` daily maker blocks.

---

## Profile 3: High-integrity, long-life infrastructure (`10–25+ years` service life)

*Typical context:* Rail wayside and rolling-stock monitoring (`BS EN 50128 / 50155`), clean-water and grid protection (`IEC 61508`, `IEC 62443`), medical devices (`IEC 62304`), and harsh-environment assets where a truck roll or recall exceeds unit hardware cost tenfold.

- **Module boundaries & determinism (`Ch 6 & 7`):** Strictly partitioned fault-containment bulkheads (hardware memory protection units [`MPUs`] or separate safety/comms microcontrollers), zero post-init dynamic heap allocation, table-driven finite-state machines, and CI-enforced static stack and worst-case execution time (`WCET`) bounds.
- **Physical-digital longevity (`Ch 7 & 8`):** Multi-source silicon footprints or daughterboard seams for high-obsolescence parts (cellular modems, flash), `>= 40%` day-one flash/RAM headroom for twenty years of cryptographic and protocol evolution (`IEC 62443`), early power-fail brown-out interrupts, conformal coating, and gloved 10-minute *poka-yoke* field replacement.
- **Technology conservatism (`Ch 9`):** Boring, standards-backed languages and toolchains (`C` under automated `MISRA C:2025` enforcement, or qualified `Rust`/`Ada` toolchains) archived in reproducible containerised build images so bit-identical binaries can be rebuilt twelve years after launch.
- **Verification & diagnostics (`Ch 11 & 12`):** Deterministic host property/fuzz testing (`100%` framing and parser coverage), automated `HIL` physical fault injection (supply-rail sags, sensor shorts/opens, `RF` drop-outs, clock stretching), and signed forensic Crash Tombstones eliminating "No Fault Found" blind swaps.
- **Institutional memory (`Ch 13–16`):** Automated requirements-to-test-to-ADR traceability in Git, mandatory paired mentoring across generational cohort handovers (`Bus Factor >= 4`), and explicit management protection of senior stewards.

---

## Side-by-side profile calibration summary

| Dimension | Profile 1: Exploratory (`< 2 yr`) | Profile 2: Commercial Fleet (`5–10 yr`) | Profile 3: Infrastructure (`10–25+ yr`) |
| :--- | :--- | :--- | :--- |
| **Hardware & `HAL` seam** | `COTS` dev kit + 1 clean domain seam | Custom PCB + `HW_REV` straps + strict `HAL` | Multi-source silicon + `MPU` bulkheads + `40%` headroom |
| **Variant mechanism** | None (single trial config) | Capability primitives + signed policy data | Formally verified policy tables + reproducible container builds |
| **Host verification loop** | Core algorithm unit tests (`< 2 s`) | `>= 75%` domain code on host (`< 5 s`) + fuzzing | Deterministic host suite + property/fuzz + `WCET`/stack gates |
| **Target / `HIL` rig** | Bench smoke test | PR virtual-target + nightly `HIL` suite | Automated `HIL` physical fault, thermal & power-sag injection |
| **Field diagnostics** | Local serial / SD debug logs | Crash Tombstone + boundary health counters | Signed Tombstone + `A/B` rollback + degraded local autonomy |
| **Living docs & `MISRA`** | `README` + C4 Mermaid + 2–3 `ADRs` | C4-in-Git + concise `arc42` + automated lint | Full Docs-as-Code traceability + automated `MISRA C:2025` CI |
| **Minimum Bus Factor** | `>= 2` | `>= 3` | `>= 4` across multi-year cohort overlap |

[[CAPTION:Table]] Tailoring Venustas architectural and socio-technical controls by system longevity profile.
