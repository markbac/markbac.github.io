---
title: "Engineering forms for Utilitas"
---

# Engineering forms for Utilitas

These are the detailed forms behind [*Utilitas*](../utilitas/index.md), worded for teams that build hardware, firmware and software. The book has [plainer versions](../utilitas/appendices/c-utilitas-instruments-and-worksheets.md), with everyday examples. Start there if you are new to them.

Copy each form into your own repository, and change it to suit. The chapter numbers below refer to *Utilitas*.

---

## 1. Quantified customer intent and "good enough" brief

*Reference: Chapters 6 and 7.*

```markdown
# Value & Intent Brief: [Product / Initiative Name]

- **Identifier / Version:** VAL-[YYYY]-[NNN] / v[1.0]
- **Direct Field Observation Completed:** [Dates, operational sites, and names of engineers who observed day-1/day-2 use]
- **Weekly Cost of Delay (`CoD`):** £[XX,000] / week ([Steady Margin | Market Window | Regulatory Cliff | Field Bleed])

## 1. Operational Problem Hypothesis

- **Who experiences the problem in the field:** [Operator / Technician / Asset Owner]
- **Measurable loss or hazard today:** [Quantified baseline cost, downtime, or safety risk]
- **Cheapest early falsifier (`Weeks 1-3`):** [Mock-up, log audit, or bench test that could disprove value]

## 2. Four-Point Quantified Outcome Bands

| Value / NFR Attribute | Current Baseline | Minimum Floor (`Must-Meet`) | Target (`Commercial Goal`) | "Good Enough" Ceiling (`Stop Polishing Above`) |
| :--- | :--- | :--- | :--- | :--- |
| [e.g. Gloved depot install time] | [18 mins] | [<= 90 s per wagon] | [45 s] | [< 30 s - zero extra crew saving] |
| [e.g. Battery service life] | [14 mos] | [>= 60 mos] | [72 mos] | [> 84 mos - exceeds bogie strip-down] |
| [e.g. False critical alarms] | [14 / 1k days] | [<= 0.5 / 1k days] | [<= 0.1 / 1k days] | [< 0.02 / 1k days] |
```

---

## 2. Five-point boundary and ambiguity gap audit

*Reference: Chapters 2, 7, and 13.*

```markdown
# Boundary & Operational Gap Audit: [Bid / Contract / Release Name]

| Audit Dimension | Priced In-Scope Baseline (Testable Bound) | Explicitly Excluded from Base | Priced Customer Option (If Desired) |
| :--- | :--- | :--- | :--- |
| **1. External System Integration** | [e.g. Signed JSON webhook per ICD-01, 72h local buffer] | [ERP / SAP asset mapping & work-order rules] | [Option B: Native SAP PM adapter +£85k NRE, +6 wks] |
| **2. Physical & Environmental Envelope** | [e.g. -25 degC to +70 degC, IP67, BS EN 50155 Vib Cat 1] | [ATEX Zone 1 explosive gas certification] | [Option C: Intrinsically safe variant +£145k NRE] |
| **3. Connectivity & Degraded Mode** | [e.g. 4 frames/day <= 2 MB/mo; customer-supplied APN] | [Roaming satellite backhaul & uncapped raw streaming] | [Option D: Managed global SIM +£0.85/unit/mo] |
| **4. Day-2 Install, Triage & RMA** | [e.g. NFC tap commissioning + 12 remote health counters] | [On-site trackside swap labour] | [Option E: Turnkey depot swap SLA +£9/unit/yr] |
| **5. Lifecycle Security & Updates** | [e.g. Dual-bank OTA engine + 5 yrs quarterly security patches] | [Hardware modem replacement on 4G sunset after Yr 8] | [Option F: Extended Yr 6-10 sustaining retainer] |
```

---

## 3. Range-based eight-bucket lifecycle TCO and NPV proposal

*Reference: Chapters 8, 9, 14, and 16.*

```markdown
# Range-Based Investment & TCO Proposal: [Initiative Name]

- **Discount Rate (`r`) / Horizon (`N`):** [12%] / [5 years]
- **Status-Quo ("Do Nothing") Cash Bleed:** [-£XXXk / year] ([Explain lost margin, manual triage, or warranty burn])

## 1. Eight-Bucket Lifecycle TCO & Return (`£`, All Multi-Year Rows Discounted at `r = 12%`)

| Cost / Revenue Bucket | Downside Scenario | Base Case | Upside Scenario | Primary Driver / Cross-Silo Note |
| :--- | :---: | :---: | :---: | :--- |
| **Shipped Active Fleet Volume (`Y1–Y5`)** | [18,000] | [38,000] | [65,000] | [Base Case Breakeven Volume = ~24,800 units] |
| **1. Upfront NRE (`Y0`, HW/FW/SW/V&V)** | [-£720k] | [-£580k] | [-£510k] | [Includes AI/automation QA verification tax] |
| **2. Tooling, Jigs & Lab Cert (`Y0`)** | [-£160k] | [-£120k] | [-£110k] | [Includes £34k automated pogo-pin factory rig] |
| **3. Unit BOM & Assembly (`PV`)** | [-£513k] | [-£1,027k] | [-£1,710k] | [£39.50 / £37.50 / £36.50 BOM across Y1–Y5, discounted @ 12%] |
| **4. Factory Test & Provisioning (`PV`)** | [-£6k] | [-£14k] | [-£23k] | [£0.50/unit automated across Y1–Y5, discounted @ 12%] |
| **5. Comms & Cloud Op-Ex (`PV`)** | [-£90k] | [-£162k] | [-£252k] | [£25k / £45k / £70k per yr; edge FFT cuts data 85%] |
| **6. Field Support, NFF & Warranty (`PV`)** | [-£198k] | [-£90k] | [-£54k] | [£55k / £25k / £15k per yr; target <= 0.4% RMA @ £180/visit] |
| **7. Sustaining & Security Upkeep (`PV`)** | [-£198k] | [-£162k] | [-£144k] | [£55k / £45k / £40k per yr; CRA / IEC 62443 + HIL upkeep] |
| **8. End-of-Life / Disposal (`Y5 PV`)** | [-£17k] | [-£31k] | [-£48k] | [£30k / £55k / £85k Year-5 cassette recycling reserve] |
| **Gross Revenue / Savings (`PV`)** | [+£1,246k] | [+£2,794k] | [+£4,921k] | [£96 / £102 / £105 ASP across Y1–Y5, discounted @ 12%] |
| **Net Present Value (`NPV` @ `12%`)** | **`-£657k`** | **`+£608k`** | **`+£2,068k`** | **Discounted Payback (Base Case): [Yr 2.3]** *(rows rounded to £1k)* |

## 2. Top Two Sensitivity Drivers & Early Falsifier Spikes

1. **[Driver 1, e.g. Winter battery/radio duty cycle]:** Test via [2-week £14k spike] before Gate 1 (`EVI = +£86k`).
2. **[Driver 2, e.g. Operator pilot conversion]:** Validate via [paid Stage 1 pilot commitment].
```

---

## 4. Fitness-gated Reuse -> Rework -> Buy -> Build canvas

*Reference: Chapter 11.*

```markdown
# Subsystem Acquisition Record: [Subsystem Name, e.g. Cellular Telemetry Transport]

- **Linked ADR:** ADR-[NNNN]

| Step (Evaluate in Order) | Candidate Asset | 1. Fitness Gate (`Pass / Fail` + Why) | 2. 5-Yr TCO (base case) | 3. In-House Skill & Bus Factor | 4. Horizon & Seam Option Value |
| :--- | :--- | :--- | :---: | :--- | :--- |
| **1. Reuse (as-is)** | [Legacy Depot Daemon v2] | **FAIL** - synchronous retries blow primary battery budget by 8x in tunnels | N/A (Rejected) | High familiarity, wrong physics | Shoehorning causes £2m RMA risk |
| **2. Rework** | [Refactor Depot framing + new sleep FSM] | **PASS** - fits RAM, latency & 60-mo power budget | `£68k` | 3 embedded engineers fluent | Clean `200-LoC` transport seam |
| **3. Buy / OSS** | [Zephyr LwM2M + commercial SIM agent] | **PASS** - proven, slightly higher flash footprint | `£94k` (incl. per-node fee) | Moderate ramp (3 wks) | Vendor agent replaceable behind seam |
| **4. Build Bespoke** | [Clean-sheet custom UDP/DTLS stack] | **PASS** - fits envelope | `£210k` | High crypto maintenance burden | Undifferentiated plumbing - avoid |

- **Selected Option:** **[Step 2: Rework / Step 3: Buy]**, isolated behind `ICD-[NNN]` adapter interface.
```

---

## 5. Fixed-price tender survival and No-Bid checklist

*Reference: Chapter 13.*

```markdown
# Mandatory Fixed-Price Tender Gate: [Tender Reference & Customer]

- [ ] **1. Pre-Bid Falsifier Spike Completed:** Top physical/integration unknown bench-tested (`Budget: £[XX]k`).
- [ ] **2. Asymmetric Gaps Closed in Writing:** Five-point Boundary & Exclusion Schedule + Priced Option Menu bound into commercial offer.
- [ ] **3. EMV Risk Reserve Priced Above Most-Likely Cost:** `Most Likely = £[X]k` + `Quantified EMV Risk Reserve = £[Y]k` (protected from uncompensated sales discounting).
- [ ] **4. Customer Dependencies Contractually Dated:** Customer-furnished equipment, simulators, and witness slots carry day-for-day relief triggers.
- [ ] **5. Hard No-Bid Red-Line Check (Any 'YES' triggers No-Bid unless CEO/CFO signs strategic exception):**
  - [ ] Does mandatory schedule sit below engineering's `Optimistic (O)` floor with uncapped penalties? (`Yes / No`)
  - [ ] Does buyer forbid boundary definitions on open-ended third-party integrations? (`Yes / No`)
  - [ ] Is base-case lifecycle net margin negative after realistic factory test and warranty TCO? (`Yes / No`)
```

---

## 6. Portfolio CD3 sequencing and Kill/Continue gate record

*Reference: Chapters 10 and 15.*

```markdown
# Portfolio Flow & Kill/Continue Record: [Quarter / Review Date]

- **Bottleneck Skill Group & Active WIP Cap:** [e.g. Embedded Safety & RF Systems - Max 3 active initiatives; 20% slack reserved]

| Rank | Initiative | Weekly `CoD` (`£/wk`) | Remaining Bottleneck Wks | `CD3` Score | Forward Incremental `NPV` (Sunk Ignored) | Kill / Trigger Status | Decision |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| 1 | [Fleet Drain Patch] | £32k | 2 | `16,000` | +£840k | Healthy | **Continue (#1)** |
| 2 | [PumpGuard-X3] | £38k | 10 | `3,800` | +£1,120k | Pilot trigger met | **Continue (#2)** |
| 3 | [Legacy Portal v4] | £6k | 14 | `428` | -£90k | Pilot orders < 40% floor | **KILL & Reallocate** |
```

---

## 7. Utilitas diagnostic scorecard (25 questions + Q26 mirror)

*Reference: Chapter 18 (`0` = No/Absent, `1` = Partial/Heroic, `2` = Systemic).*

| # | Diagnostic Question | Score (`0–2`) |
| :----- | :------------------------------------------------------------ | :------------: |
| **1** | **Customer Line of Sight & Quantified Intent** | |
| 1 | Do working engineers directly observe real field installation, operation, and maintenance before spec sign-off? | |
| 2 | Are key outcomes specified in four-point numeric bands (*Baseline*, *Floor*, *Target*, *"Good Enough" Ceiling*)? | |
| 3 | Do teams actively stop polishing commodity subsystems once the verified *"Good Enough" Ceiling* is met? | |
| 4 | Are day-two workflows (gloved install, remote triage, offline buffering, RMA swap) verified before Gate 3? | |
| 5 | Are stakeholder solution requests reframed into testable value hypotheses before locking implementation? | |
| **2** | **Closing Ambiguity Gaps & Commercial Structures** | |
| 6 | Does every bid or charter pass a 5-point Boundary & Operational Gap Audit with priced option menus? | |
| 7 | Are two-stage discovery or target-cost contracts used where procurement permits on novel R&D? | |
| 8 | On mandatory fixed-price tenders, are pre-bid spikes (`1-3%`) funded on top physical/integration unknowns? | |
| 9 | Do fixed-price bids hold a quantified `EMV` Risk Reserve and dated Customer Dependency Schedule? | |
| 10 | Are written **No-Bid Red Lines** enforced when mandatory tender physics or risk transfer fail? | |
| **3** | **Range-Based Proposals & Lifecycle TCO** | |
| 11 | Do business cases use downside / base / upside scenarios and breakeven volume instead of 4-decimal point NPV theatre? | |
| 12 | Do Gate 1 models price all eight physical-digital TCO buckets (incl. factory test time & NFF truck-rolls)? | |
| 13 | Are cross-silo trade-offs (`+£1` BOM/NRE to save `£10` factory/warranty op-ex) approved across departmental budgets? | |
| 14 | Are AI generation and automation costed across full lifecycle TCO (spec, QA verification tax, Yr 1-7 upkeep)? | |
| 15 | Are sensitivity swings run to isolate the top two variables capable of turning NPV negative? | |
| **4** | **Cost of Delay, Reuse -> Build, & Value of Information** | |
| 16 | Does every active programme publish an agreed weekly **Cost of Delay (`£/week`)**? | |
| 17 | Are prototype, test-rig, and lab expediting choices decided rapidly against critical-path Cost of Delay saved? | |
| 18 | Does architecture follow **Reuse -> Rework -> Buy -> Build**, rejecting legacy shoehorning when fitness fails? | |
| 19 | Are external modules and legacy dependencies isolated behind narrow interfaces to protect option value? | |
| 20 | Are early spikes timeboxed and priced below their **Expected Value of Information (`EVI`)**? | |
| **5** | **Portfolio Flow, Kill Criteria, & Field Value Telemetry** | |
| 21 | Is active portfolio WIP capped at bottleneck skill capacity with `15-20%` strategic slack? | |
| 22 | Are competing bets sequenced by **CD3** with explicit displacement when urgent work enters? | |
| 23 | Do investments carry pre-agreed **Kill / Pivot Criteria** judged on forward cash flows (ignoring sunk spend)? | |
| 24 | Are field value metrics (active fleet ratio, alarm precision, realised unit TCO) paired with anti-Goodhart guardrails? | |
| 25 | Does leadership run blame-free **12-to-24-month Business-Case Retros** against Gate 1 range forecasts? | |
| | **Total Scored Readiness (Maximum `50`)** | **`__ / 50`** |
| **Q26** | **Unscored Personal Mirror:** *Where in the past 12 months did I defend a pet solution past "good enough", squeeze a silo budget at TCO's expense, or protect a sunk-cost commitment after its assumptions failed?* | *(Written reflection)* |

[[CAPTION:Table]] Standalone Utilitas Value and Economics Diagnostic scorecard.

---

## 8. Expected Value of Information (`EVI`) falsifier spike brief

*Reference: Chapter 12.*

```markdown
# EVI Falsifier Spike Brief: SPIKE-[YYYY]-[NNN]

- **One-Way Decision Protected:** [e.g. Ultrasonic polycarbonate vs. die-cast bolted housing tooling]
- **Uninformed Choice (Without Spike):** [Choice B, Expected Cost = -£170k]
- **Falsifiable Question Tested:** [Single concrete physical, RF, customer, or integration hypothesis]
- **Timebox & Hard Cost Cap:** [e.g. 2 weeks; £14k lab/parts + £5k schedule CoD = £19k total]
- **Decision Rule Before Running:**
  - If [objective pass threshold], select [Choice A] (residual risk = [£X]).
  - If [objective fail threshold], select [Choice B] before committing tooling/contract.
- **Estimated Net EVI Gain:** [+£86.7k (> 4.5x spike cost); approve if EVI > 2x spike cost]
- **Residual Imperfect-Test Caveat:** [False-pass / false-fail limits of the accelerated test]
```

---

## 9. One-page CFO "Do Nothing" engineering investment proposal

*Reference: Chapters 8 and 16.*

```markdown
# Risk-Adjusted Engineering Proposal: [Initiative Name, e.g. Hotspot Seam & HIL Upgrade]

- **Sponsor & Engineering Lead:** [Names] | **Date:** [YYYY-MM-DD]

## 1. Status-Quo ("Do Nothing") Annual Cash Bleed (Never £0)
- **Release / Schedule Delay Cost:** [e.g. 4 releases/yr x 3.5 wks regression x £18k/wk CoD = £252k/yr]
- **Recurring Operational / Triage Labour:** [e.g. 1.5 FTE manual triage = £135k/yr]
- **Expected Outage / Warranty Exposure:** [e.g. 25% annual probability x £300k penalty = £75k/yr]
- **Total Status-Quo Annual Bleed:** [**~£462k / year**]

## 2. Bounded Intervention Cost & 3-Year Return (Discount Rate: 12%)
- **Upfront Effort Range (`P10 / P50 / P90`):** [8 / 10 / 13 wks = -£72k / -£90k / -£117k NRE]
- **Verified Annual Recovery Range:** [£260k – £340k / year (`base case = £300k/yr`)]
- **Discounted Payback (base case):** [< 4.5 months] | **3-Year NPV (base case):** [**+£630k**]

## 3. Verifiable Post-Investment Proof
- **Measured Metric & Window:** [e.g. End-to-end release regression drops from 18 days to <= 4 days
  and unplanned triage drops below 0.5 FTE within two releases of completion.]
```

---

## How much to use

Just as delivery ceremony scales with consequence of failure, economic governance scales with capital exposure, fleet volume, and commercial structure.

A team of six testing an idea should not spend three weeks on a cash-flow table. A manufacturer committing to `150,000` units and a ten-year contract should.

Across every profile below, the **twelve principles of Utilitas** hold without exception; only the weight of the worksheets changes.

---

### Comparing the five economic profiles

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

### Translating the eight TCO buckets for pure-software and cloud-native teams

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

### Three transition traps to avoid

1. **Graduating from Profile 1 to Profile 2 too late.** Many successful hardware-software ventures validate early demand with breadboard/Raspberry-Pi-grade prototypes (`Profile 1`) and then ship `15,000` commercial units without ever running `Profile 2`'s eight-bucket TCO, factory test-time, and NFF warranty arithmetic. Run the full `Profile 2` Gate 1 review the moment cumulative fleet volume crosses `1,000` units or multi-year support obligations attach.
2. **Treating internal platforms (`Profile 4`) as captive monopolies.** Internal platform teams frequently forget Principle 2 (*the customer is not the executive sponsor*). Mandating that product teams use a clumsy internal framework that *increases* day-to-day friction destroys enterprise flow even if the platform VP's roadmap looks green. Internal platforms prove their *Utilitas* only when product teams choose them voluntarily because they save real hours and lower defect escape.
3. **Ignoring variable cloud and inference unit economics (`Profile 5`).** Pure-software teams often assume marginal cost is near zero, then watch gross margin collapse under high-volume tenants because per-request LLM inference, cross-AZ egress, high-cardinality observability logs, and unindexed database queries were never priced in Bucket 3 and Bucket 5 before launch. Instrument unit cost per active tenant or workflow alongside feature adoption from day one.
