---
title: "Appendix D: Economic Operating Profiles"
---

# Appendix D: Economic Operating Profiles

Just as delivery ceremony scales with consequence of failure, economic governance scales with capital exposure, fleet volume, and commercial structure.

A six-person venture testing whether industrial customers care about acoustic valve-leak detection should not spend three weeks constructing an eight-bucket discounted cash-flow table before building a bench prototype. Conversely, a manufacturer committing `£1.8m` of NRE and `150,000` potted field units to a ten-year infrastructure contract cannot afford startup informality.

Across every profile below, the **twelve principles of Utilitas** hold without exception; only the weight of the worksheets changes.

---

## Comparing the four economic profiles

| Dimension | 1. Early Venture / Discovery Profile | 2. Commercial Fleet & Product Profile | 3. Rigid Regulated / Public Tender Profile | 4. Internal Platform & Enablement Profile |
| :--- | :--- | :--- | :--- | :--- |
| **Typical Context** | Pre-product-market-fit startup or R&D incubator (`< 20` staff) testing core customer willingness-to-pay. | Established product company shipping `5,000` to `500,000+` physical-digital or SaaS units across multi-year lifecycles. | Defence, rail, utilities, medical, or public infrastructure fixed-price/framework procurement. | Internal developer platform, HIL test infrastructure, or shared embedded SDK serving internal product streams. |
| **Customer Line of Sight (`Ch 6`)** | Co-design directly beside 3–5 pilot operators weekly; founders and engineers do field installs personally. | Mandatory pre-Gate-1 site observations (`day-1` & `day-2`) plus quarterly field-support rotation for leads. | Pre-bid site walkdowns, operator user-group sessions where permitted, and human-factors/maintainer trials in Phase 1. | Shadow internal stream engineers during real builds, releases, and hardware debugging sessions (never survey-only). |
| **Intent & Ambiguity (`Ch 6–7`)** | One-page problem hypothesis + 3 numeric outcome targets + explicit "good enough" prototype cap. | Full four-point outcome bands + five-point Boundary & Operational Gap Audit with priced option tiers. | Contractual Assumption & Exclusion Schedule + priced option rate card bound formally into tender submission. | Quantified friction reduction (`e.g. cut HIL queue from 6h to 20m`; adoption **earned**, never mandated by decree). |
| **Economic & TCO Rigour (`Ch 8–9`)** | Napkin unit-economics floor check (`Target Price > 2.5x plausible BOM + annual op-ex`) + runway burn rate. | Full range-based (`P10 / P50 / P90`) 8-bucket TCO & NPV model (`12%` discount) + volume crossover checks. | Full 8-bucket TCO + explicit `EMV` Risk Contingency Reserve + liquidated-damages / warranty exposure model. | "Do Nothing" friction bleed (`hours wasted x loaded rate + delayed product CoD`) vs platform NRE & upkeep TCO. |
| **Reuse -> Build & Spikes (`Ch 11–12`)** | Aggressive **Buy / OSS** behind thin seams to maximise learning speed; custom-build *only* the core differentiator. | Formal *Reuse -> Rework -> Buy -> Build* canvas; `EVI`-sized spikes on one-way tooling/silicon doors. | Strict fitness check against safety/security (`SIL / DAL / IEC 62443`) contamination before reusing legacy code; `1-3%` pre-bid spikes. | Prefer proven open-source/commercial tools first; build custom internal tooling *only* where domain hardware demands it. |
| **Portfolio & Kill Gates (`Ch 10, 15`)** | Hard `WIP = 1` bet at a time; pivot or kill every 6–8 weeks if pilot customers refuse paid commitments. | Bottleneck WIP cap (`15–20%` slack), `CD3` sequencing, pre-agreed Gate 1 kill triggers, 18-month cash-flow retro. | Hard **No-Bid Red Lines** before tender submission; dated Customer Dependency relief clauses during execution. | Kill internal platform features that fewer than two product teams adopt voluntarily within two quarters. |

[[CAPTION:Table]] Tailoring Utilitas instruments across four common economic operating profiles.

---

## Two transition traps to avoid

1. **Graduating from Profile 1 to Profile 2 too late.** Many successful hardware-software ventures validate early demand with breadboard/Raspberry-Pi-grade prototypes (`Profile 1`) and then ship `15,000` commercial units without ever running `Profile 2`'s eight-bucket TCO, factory test-time, and NFF warranty arithmetic. Run the full `Profile 2` Gate 1 review the moment cumulative fleet volume crosses `1,000` units or multi-year support obligations attach.
2. **Treating internal platforms (`Profile 4`) as captive monopolies.** Internal platform teams frequently forget Principle 2 (*the customer is not the executive sponsor*). Mandating that product teams use a clumsy internal framework that *increases* day-to-day friction destroys enterprise flow even if the platform VP's roadmap looks green. Internal platforms prove their *Utilitas* only when product teams choose them voluntarily because they save real hours and lower defect escape.
