---
title: "Appendix D: Economic Operating Profiles"
---

# Appendix D: Economic Operating Profiles

Just as delivery ceremony scales with consequence of failure, economic governance scales with capital exposure, fleet volume, and commercial structure.

A six-person venture testing whether industrial customers care about acoustic valve-leak detection should not spend three weeks constructing an eight-bucket discounted cash-flow table before building a bench prototype. Conversely, a manufacturer committing `£1.8m` of NRE and `150,000` potted field units to a ten-year infrastructure contract cannot afford startup informality.

Across every profile below, the **twelve principles of Utilitas** hold without exception; only the weight of the worksheets changes.

---

## Comparing the five economic profiles

| Dimension | 1. Early Venture / Discovery | 2. Commercial Physical-Digital Fleet | 3. Rigid Regulated / Public Tender | 4. Internal Platform & Enablement | 5. Pure-Software / Cloud-Native |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Typical Context** | Pre-product-market-fit startup or R&D incubator (`< 20` staff) testing core willingness-to-pay. | Established product company shipping `5,000` to `500,000+` connected hardware units across multi-year lifecycles. | Defence, rail, utilities, medical, or public infrastructure fixed-price/framework procurement. | Internal developer platform, HIL test infrastructure, or shared SDK serving internal product streams. | SaaS, B2B API, data/AI platform, or enterprise web/mobile software with continuous cloud deployment and zero physical manufacturing. |
| **Customer Line of Sight (`Ch 6`)** | Co-design directly beside 3–5 pilot operators weekly; founders and engineers do field installs personally. | Mandatory pre-Gate-1 site observations (`day-1` & `day-2`) plus quarterly field-support rotation for leads. | Pre-bid site walkdowns, operator user-group sessions where permitted, and maintainer trials in Phase 1. | Shadow internal stream engineers during real builds, releases, and debugging sessions (never survey-only). | Shadow real end-users through workflows, join live support/incident calls, and audit product usage funnels directly with engineers. |
| **Intent & Ambiguity (`Ch 6–7`)** | One-page problem hypothesis + 3 numeric outcome targets + explicit "good enough" prototype cap. | Full four-point outcome bands + five-point Boundary & Operational Gap Audit with priced option tiers. | Contractual Assumption & Exclusion Schedule + priced option rate card bound formally into tender submission. | Quantified friction reduction (`e.g. cut HIL queue from 6h to 20m`; adoption **earned**, never mandated). | Four-point outcome bands (`latency, conversion, support-ticket rate`) + explicit API/SLA/data-residency gap audit before enterprise deals. |
| **Economic & TCO Rigour (`Ch 8–9`)** | Napkin unit-economics floor check (`Target Price > 2.5x plausible variable cost`) + runway burn rate. | Full three-scenario (downside / base / upside) 8-bucket TCO & NPV model (`12%` discount) + volume crossover checks. | Full 8-bucket TCO + explicit `EMV` Risk Contingency Reserve + liquidated-damages / warranty exposure model. | "Do Nothing" friction bleed (`hours wasted x loaded rate + delayed product CoD`) vs platform NRE & upkeep TCO. | Range-based 8-bucket cloud TCO (see translation table below): per-tenant compute, LLM/API inference, egress, observability, and SRE toil. |
| **Reuse -> Build & Spikes (`Ch 11–12`)** | Aggressive **Buy / OSS** behind thin seams to maximise learning speed; build *only* core differentiator. | Formal *Reuse -> Rework -> Buy -> Build* canvas; `EVI`-sized spikes on one-way tooling/silicon doors. | Strict fitness check against safety/security (`SIL / DAL / IEC 62443`) contamination before reusing legacy code; `1-3%` pre-bid spikes. | Prefer proven OSS/commercial tools first; build custom tooling *only* where domain constraints demand it. | Default to managed cloud services & mature OSS behind narrow adapter interfaces; price vendor lock-in switching cost vs custom build NRE. |
| **Portfolio & Kill Gates (`Ch 10, 15`)** | Hard `WIP = 1` bet at a time; pivot or kill every 6–8 weeks if pilot customers refuse paid commitments. | Bottleneck WIP cap (`15–20%` slack), `CD3` sequencing, pre-agreed Gate 1 kill triggers, 18-month cash-flow retro. | Hard **No-Bid Red Lines** before tender submission; dated Customer Dependency relief clauses during execution. | Kill internal platform features that fewer than two product teams adopt voluntarily within two quarters. | Bottleneck WIP cap (`15–20%` slack), `CD3` sequencing, cohort retention / gross-margin kill triggers, and 6-to-12-month feature retirement audits. |

[[CAPTION:Table]] Tailoring Utilitas instruments across five economic operating profiles, including pure-software and cloud-native products.

---

## Translating the eight TCO buckets for pure-software and cloud-native teams

Digital-only teams apply the exact same eight-bucket TCO discipline from Chapter 9 without translating hardware jargon by hand:

| Chapter 9 TCO Bucket | Physical-Digital Meaning | Pure-Software / Cloud-Native Equivalent |
| :--- | :--- | :--- |
| **1. Upfront NRE** | HW, mechanical, firmware, cloud, and V&V build effort | Product, backend, frontend, data, and security engineering build effort |
| **2. Tooling & Initial Certification** | Moulds, factory test rigs, EMC/safety lab fees | `SOC 2` / `ISO 27001` / `PCI` assurance, CI/staging environments, load-test harnesses |
| **3. Variable Unit Cost (`x Scale`)** | Unit BOM, silicon, enclosure, assembly | Per-tenant/per-request cloud compute, database IOPS, LLM/API inference tokens, variable SaaS licences |
| **4. Provisioning & Pipeline Cost** | Factory flashing, calibration, CM test seconds | CI/CD build minutes, automated tenant onboarding, schema-migration and release pipelines |
| **5. Runtime Infrastructure Op-Ex** | Cellular SIMs, airtime, cloud ingestion | Cloud egress, CDN, observability/log/trace ingestion, multi-region failover overhead |
| **6. Support & Operational Failure** | Field installs, truck-rolls, NFF warranty RMAs | Support-desk escalations, SRE/on-call incident toil, SLA breach credits, latency-driven churn |
| **7. Sustaining & Compliance Upkeep** | Modem sunsets, EOL PCB re-spins, `IEC 62443` | CVE/dependency patching, cloud/third-party API deprecations, FinOps tuning, annual audits |
| **8. End-of-Life & Retirement** | Physical removal, WEEE/battery disposal | Legacy API/version sunsetting, tenant data export / GDPR erasure, retiring obsolete datastores |

[[CAPTION:Table]] Direct mapping of Chapter 9's eight lifecycle TCO buckets from physical-digital fleets to pure-software and cloud-native systems.

---

## Three transition traps to avoid

1. **Graduating from Profile 1 to Profile 2 too late.** Many successful hardware-software ventures validate early demand with breadboard/Raspberry-Pi-grade prototypes (`Profile 1`) and then ship `15,000` commercial units without ever running `Profile 2`'s eight-bucket TCO, factory test-time, and NFF warranty arithmetic. Run the full `Profile 2` Gate 1 review the moment cumulative fleet volume crosses `1,000` units or multi-year support obligations attach.
2. **Treating internal platforms (`Profile 4`) as captive monopolies.** Internal platform teams frequently forget Principle 2 (*the customer is not the executive sponsor*). Mandating that product teams use a clumsy internal framework that *increases* day-to-day friction destroys enterprise flow even if the platform VP's roadmap looks green. Internal platforms prove their *Utilitas* only when product teams choose them voluntarily because they save real hours and lower defect escape.
3. **Ignoring variable cloud and inference unit economics (`Profile 5`).** Pure-software teams often assume marginal cost is near zero, then watch gross margin collapse under high-volume tenants because per-request LLM inference, cross-AZ egress, high-cardinality observability logs, and unindexed database queries were never priced in Bucket 3 and Bucket 5 before launch. Instrument unit cost per active tenant or workflow alongside feature adoption from day one.
