---
title: "Appendix C: Utilitas Instruments and Worksheets"
---

# Appendix C: Utilitas Instruments and Worksheets

These nine plain-text Markdown worksheets put the Part Two and Part Three instruments into version control alongside product charters, bids, and Architecture Decision Records (`ADRs`). Keep numbers in honest ranges (`£`) and preserve every mandatory boundary field.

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

### Worked example: the sensor in Chapter 8

This is the full working for the invented sensor. The figures in the worksheet above are for the same product.

**The formula.** A cash flow `CF` that arrives in year `t` is worth less today. At a discount rate `r`, the net present value (`NPV`) is the sum over all years:

$$\text{NPV} = \sum_{t=0}^{N} \frac{CF_t}{(1 + r)^t}$$

**Three scenarios.** Each column changes every input at once. They are not percentiles. If you need a true P10, P50 and P90, run a simulation over the input ranges, and state which inputs you assumed move together.

| Metric (`12%` Discount, 5-Year Uniform Shipments) | Downside Scenario | Base Case | Upside Scenario |
| :--- | :--- | :--- | :--- |
| **Upfront NRE & Certification (`Year 0`)** | `-£880k` (52 wks) | `-£700k` (44 wks) | `-£620k` (40 wks) |
| **5-Year Shipped Volume (`Y1–Y5` uniform)** | `18,000` units (`3,600/yr`) | `38,000` units (`7,600/yr`) | `65,000` units (`13,000/yr`) |
| **Net Unit Margin (ASP minus BOM & test)** | `£56` / unit (`£96 - £40`) | `£64` / unit (`£102 - £38`) | `£68` / unit (`£105 - £37`) |
| **Annual Support, Cloud & Warranty Op-Ex** | `-£135k` / yr (`2.5%` fault) | `-£115k` / yr (`0.8%` fault) | `-£125k` / yr (`0.4%` fault) |
| **End-of-Life Disposal Reserve (`Year 5`)** | `-£30k` | `-£55k` | `-£85k` |
| **Net Present Value (`NPV` @ `12%`)** | **`-£657k`** | **`+£608k`** | **`+£2,068k`** |
| **Discounted Payback Period** | Not reached in 5 yrs | **Year 2.3** | **Year 0.9** |

[[CAPTION:Table]] Range-based five-year investment proposal replacing single-point precision theatre (exact `12%` discounting, rounded to nearest `£1k`; full breakdown in the worksheet above).

The break-even volume in the Base Case is about 24,800 units.

```chart type=waterfall title="Base case: from revenue to NPV (present value at 12%)" unit="k" height=360
Revenue | =2794
NRE | -580
Tooling and cert | -120
BOM and assembly | -1027
Factory test | -14
Comms and cloud | -162
Field support | -90
Sustaining | -162
Disposal | -31
NPV | =608
```
[[CAPTION:Figure]] Where the Base Case money goes, in £k of present value (rows from the worksheet above). Bill of materials costs more than everything spent before launch.

The next table checks the Base Case by hand. Each year ships 7,600 units at £64 (£486.4k), less £115k of running cost, which leaves £371.4k. Year 5 also pays £55k for disposal.

| Base Case Cash Flow (`£k`) | `Year 0` | `Year 1` | `Year 2` | `Year 3` | `Year 4` | `Year 5` | **Total / NPV** |
| :---------------------- | :-------: | :-------: | :-------: | :-------: | :-------: | :-------: | :---------: |
| **Undiscounted Net Cash Flow** | `-700.0` | `+371.4` | `+371.4` | `+371.4` | `+371.4` | `+316.4` | `+1,102.0` |
| **Discount Factor (`r = 12%`)** | `1.000` | `0.893` | `0.797` | `0.712` | `0.636` | `0.567` | — |
| **Present Value (`PV`)** | `-700.0` | `+331.6` | `+296.1` | `+264.4` | `+236.0` | `+179.5` | **`+607.6`** |
| **Cumulative Discounted Cash Flow** | `-700.0` | `-368.4` | `-72.3` | `+192.0` | `+428.1` | `+607.6` | **Payback: Yr 2.3** |

[[CAPTION:Table]] Year-by-year Base Case discounted cash-flow verification (`NPV ≈ +£608k`).

Last, change one input at a time and hold the others at the Base Case.

```vega-lite
{
 "width": 520,
 "height": 190,
 "data": {
  "values": [
   {
    "input": "Shipped volume (18,000 to 65,000)",
    "side": "Pessimistic",
    "from": 608,
    "to": -315
   },
   {
    "input": "Shipped volume (18,000 to 65,000)",
    "side": "Optimistic",
    "from": 608,
    "to": 1853
   },
   {
    "input": "Net unit margin (£56 to £68)",
    "side": "Pessimistic",
    "from": 608,
    "to": 388
   },
   {
    "input": "Net unit margin (£56 to £68)",
    "side": "Optimistic",
    "from": 608,
    "to": 717
   },
   {
    "input": "Upfront NRE (£880k to £620k)",
    "side": "Pessimistic",
    "from": 608,
    "to": 428
   },
   {
    "input": "Upfront NRE (£880k to £620k)",
    "side": "Optimistic",
    "from": 608,
    "to": 688
   },
   {
    "input": "Annual op-ex (£135k to £115k)",
    "side": "Pessimistic",
    "from": 608,
    "to": 536
   },
   {
    "input": "Annual op-ex (£135k to £115k)",
    "side": "Optimistic",
    "from": 608,
    "to": 608
   }
  ]
 },
 "layer": [
  {
   "mark": {
    "type": "bar",
    "height": 26
   },
   "encoding": {
    "y": {
     "field": "input",
     "type": "nominal",
     "sort": [
      "Shipped volume (18,000 to 65,000)",
      "Net unit margin (£56 to £68)",
      "Upfront NRE (£880k to £620k)",
      "Annual op-ex (£135k to £115k)"
     ],
     "title": null,
     "axis": {
      "labelLimit": 320
     }
    },
    "x": {
     "field": "from",
     "type": "quantitative",
     "title": "NPV (£k), all other inputs at Base Case",
     "scale": {
      "domain": [
       -500,
       2000
      ]
     }
    },
    "x2": {
     "field": "to"
    },
    "color": {
     "field": "side",
     "type": "nominal",
     "title": null,
     "scale": {
      "domain": [
       "Pessimistic",
       "Optimistic"
      ],
      "range": [
       "#BA7517",
       "#0F6E56"
      ]
     },
     "legend": {
      "orient": "top"
     }
    }
   }
  },
  {
   "mark": {
    "type": "rule",
    "strokeWidth": 2
   },
   "encoding": {
    "x": {
     "datum": 608
    }
   }
  },
  {
   "mark": {
    "type": "rule",
    "strokeDash": [
     5,
     4
    ],
    "color": "#A32D2D"
   },
   "encoding": {
    "x": {
     "datum": 0
    }
   }
  }
 ]
}
```
[[CAPTION:Figure]] One-at-a-time sensitivity for the proposal above. The solid line is the Base Case NPV (`+£608k`) and the dashed line is zero. Volume is the only single input that takes the NPV below zero.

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

### Worked example: the glued case in Chapter 12

Costs are relative to a glued case that never fails.

| Choice | Working | Expected cost |
| :----------------- | :------------------------------------------------------ | ----------: |
| Glue, no test | 0.30 × £950,000 | £285,000 |
| Bolts, no test | £120,000 parts + £40,000 tooling + £10,000 remaining risk | £170,000 |
| Test, then choose | £19,000 test + 0.70 × £19,000 + 0.30 × £170,000 | £83,300 |

[[CAPTION:Table]] The three choices. The test is worth £170,000 − £83,300 = £86,700.

- **The test:** £14,000 for the laboratory and samples, plus half a week of delay at £10,000 a week.
- **The £19,000 in the middle term** is a different figure that happens to be the same. It is the risk left after a pass: 2% of £950,000.
- **If the test is weak,** use a larger remaining risk. Suppose that 15% of the cases that pass still fail in use. The middle term becomes 0.70 × £142,500, and the total rises to £169,750. The test is then worth almost nothing.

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
