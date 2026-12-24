---
title: "Chapter 18: Assessing Readiness and the Utilitas Diagnostic"
---

# Chapter 18: Assessing Readiness and the Utilitas Diagnostic

Organisations rarely admit that their business cases are theatrical or that their specifications ignore operational reality. On paper, every company claims to be customer-centric and commercially disciplined.

To cut past good intentions, the **Utilitas Value and Economics Diagnostic** tests twenty-five observable practices across five domains (plus one unscored personal mirror for leadership). Score your organisation on evidence from the **last six months of actual bids, product gates, and deployed releases**, never on what process binders claim should happen:

- **`2` (Yes - Systemic):** Routinely practised and protected even under quarter-end commercial pressure.
- **`1` (Partial - Heroic):** Practised occasionally by strong leads, but skipped when schedules or deals tighten.
- **`0` (No - Absent or Inverted):** Rarely happens, or incentives actively reward the opposite.

*(A standalone single-table scorecard appears in Appendix C for team workshops.)*

---

## Domain 1: Customer line of sight and quantified intent (`Q1–Q5`)

- **Q1.** Did working engineers (not only sales or product proxies) directly observe end-users installing, operating, and maintaining the product in real field conditions prior to specification sign-off?
  *Evidence check:* Name the engineers, dates, and operational sites visited on your last two programmes.
- **Q2.** Are primary value attributes expressed in four-point numeric bands (*Baseline*, *Minimum Floor*, *Target*, and *"Good Enough" Ceiling*) rather than adjectives like *"fast"* or *"intuitive"*?
  *Evidence check:* Inspect three headline requirements in a current specification.
- **Q3.** Does engineering actively stop polishing commodity subsystems once the verified *"Good Enough" Ceiling*, quality, and maintainability criteria are met?
  *Evidence check:* Identify one subsystem in the last year where scope or abstraction was deliberately capped as good enough.
- **Q4.** Are day-two operational workflows (gloved commissioning, remote fault triage, offline buffering, RMA unit swap) specified and verified alongside day-one functional demos?
  *Evidence check:* Check whether field support and installation time per unit were tested before Gate 3.
- **Q5.** Are stakeholder solution requests routinely reframed into testable problem-and-value hypotheses before locking hardware or software implementation?
  *Evidence check:* Show a recent request where a simpler mechanism replaced an expensive assumed feature.

---

## Domain 2: Closing ambiguity gaps and commercial structures (`Q6–Q10`)

- **Q6.** Does every commercial bid or Phase 1 charter undergo a structured Boundary & Operational Gap Audit to eliminate asymmetric customer-versus-business assumptions?
  *Evidence check:* Inspect your last signed contract or product brief for explicit in-scope vs priced-option boundaries.
- **Q7.** Where procurement permits, does the organisation use two-stage discovery-gated or target-cost contracts rather than defaulting blindly to single-stage fixed price on novel R&D?
  *Evidence check:* Review contract models across active bespoke/platform programmes.
- **Q8.** On mandatory single-stage fixed-price tenders, does leadership fund pre-bid technical spikes (`1–3%` of bid value) on top physical or integration unknowns before submitting a binding price?
  *Evidence check:* Check bid budgets from your last three fixed-price tenders.
- **Q9.** Do fixed-price bids include a quantified Expected Monetary Value (`EMV`) Risk Contingency Reserve and Customer Dependency Schedule protected from arbitrary sales discounting?
  *Evidence check:* Compare engineering's conditional risk estimate to the final submitted commercial price.
- **Q10.** Does the organisation enforce written **No-Bid Red Lines** and actually walk away when mandatory tender physics or risk transfer cannot close profitably?
  *Evidence check:* Name at least one bid declined on economic/technical grounds in the past eighteen months.

---

## Domain 3: Range-based proposals and lifecycle TCO (`Q11–Q15`)

- **Q11.** Are investment proposals presented in three-point ranges (downside, base, and upside scenarios) with explicit breakeven volume rather than single-point four-decimal NPV spreadsheets?
  *Evidence check:* Open the last two approved board business cases.
- **Q12.** Do Gate 1 economic models include all eight physical-digital TCO buckets (NRE, tooling/cert, BOM, factory test minutes, comms/cloud op-ex, field truck-rolls/NFF, sustaining compliance, and end-of-life)?
  *Evidence check:* Check whether factory test seconds and field visit rates were priced before PCB freeze.
- **Q13.** Are cross-silo budget trade-offs (e.g. `+£1.50` BOM or `+£35k` test-jig NRE to save `£250k` in factory or warranty op-ex) actively approved rather than blocked by departmental cost caps?
  *Evidence check:* Find one documented cross-budget trade-off ADR from the past year.
- **Q14.** Are AI code generation and build/test automation evaluated across full lifecycle TCO (including specification, QA verification tax, and multi-year maintenance comprehension cost)?
  *Evidence check:* Check how AI-generated or automated artefacts are reviewed and costed.
- **Q15.** Are sensitivity swings run on every major proposal to identify the top two variables capable of turning NPV negative?
  *Evidence check:* Ask the programme sponsor which two variables dominate downside risk today.

---

## Domain 4: Cost of Delay, Reuse -> Build, and Value of Information (`Q16–Q20`)

- **Q16.** Does every active programme have an agreed order-of-magnitude weekly **Cost of Delay (`£/week`)** visible to both engineering leads and procurement?
  *Evidence check:* Ask three leads on a live project what one week of critical-path slip costs in pounds.
- **Q17.** Are expediting decisions (quick-turn PCBs, extra HIL rigs, lab slots) made rapidly by comparing spend against critical-path Cost of Delay saved?
  *Evidence check:* Check how long the last `£5k–£15k` bottleneck tool/prototype approval took.
- **Q18.** Does subsystem architecture follow the ordered **Reuse -> Rework -> Buy -> Build** hierarchy, strictly rejecting legacy shoehorning when fitness-for-purpose fails?
  *Evidence check:* Inspect ADRs on your last two major Reuse vs Buy vs Build choices.
- **Q19.** Are external vendor modules and legacy dependencies isolated behind narrow interface adapters to preserve future switching option value?
  *Evidence check:* Estimate the cost of swapping your primary cellular modem, cloud broker, or MCU vendor.
- **Q20.** Are Phase 1 spikes timeboxed and priced against the **Expected Value of Information (`EVI`)** so teams neither gamble blindly on one-way doors nor drift into open-ended research?
  *Evidence check:* Review the falsifiable question and cost cap on recent technical spikes.

---

## Domain 5: Portfolio flow, kill criteria, and field telemetry (`Q21–Q25`)

- **Q21.** Is active portfolio work in progress (`WIP`) capped to match bottleneck skill capacity (with `15–20%` strategic slack) rather than starting every positive-NPV idea simultaneously?
  *Evidence check:* Check how many concurrent programmes your top principal/RF/safety engineers are split across today.
- **Q22.** Are competing initiatives sequenced using **CD3 (`Cost of Delay / Remaining Bottleneck Duration`)** with explicit displacement of lower-priority work when urgent bets arrive?
  *Evidence check:* Name what was formally paused the last time an urgent initiative entered the portfolio.
- **Q23.** Does every major investment carry pre-agreed, objective **Kill / Pivot Criteria** evaluated on forward incremental cash flows (ignoring sunk spend)?
  *Evidence check:* Name one initiative paused, descoped, or stopped cleanly on economic triggers in the past two years.
- **Q24.** Does deployed product telemetry measure verified operational value and realised unit TCO (active fleet ratio, actionable alarm precision, NFF rate) paired with anti-Goodhart guardrails?
  *Evidence check:* Inspect your monthly product review pack for field outcome vs shipped-feature counts.
- **Q25.** Does leadership conduct a blame-free **12-to-24-month Business-Case Retro** comparing realised cash flows and TCO against original Gate 1 range forecasts?
  *Evidence check:* Produce the most recent post-launch economic calibration note.

---

## Question 26 (Unscored): The personal mirror

> **Q26.** *Looking honestly at your own decisions over the past twelve months - as an engineer, architect, product manager, or executive - where did you defend a pet technical solution past "good enough", squeeze a silo budget at the expense of lifecycle TCO, or keep funding a sunk-cost project because admitting the assumptions had failed felt uncomfortable?*

Do not score Question 26. Write down the answer privately before leading any Utilitas change across your team.

---

## Four-stage progressive adoption

| Diagnostic Score | Operating Reality | Immediate Adoption Focus (`90 Days`) |
| :--- | :--- | :--- |
| **`0–16` (Value-Blind)** | Siloed budgets, mediated specs, single-point ROI fiction, overloaded roadmap. | **Stage 1 (Visibility):** Put engineers into two customer field sites; publish weekly Cost of Delay on your flagship project; run a 5-point Ambiguity Gap Audit on your next bid or charter. |
| **`17–25` (Emerging Numeracy)** | Direct customer sight exists in pockets, but bids and Gate 1 designs still omit full lifecycle TCO. | **Stage 2 (Lifecycle Pricing):** Mandate three-scenario (downside / base / upside) 8-bucket TCO models, *Reuse -> Rework -> Buy -> Build* canvases, and `EVI`-sized falsifier spikes before Gate 1 freeze. |
| **`26–37` (Portfolio Discipline)** | Product economics are sound, yet overloaded shared bottlenecks and zombie projects still drain returns. | **Stage 3 (Portfolio Flow):** Cap portfolio WIP at bottleneck capacity (`15–20%` slack), sequence competing bets by `CD3`, enforce pre-agreed kill triggers, and uphold written No-Bid red lines. |
| **`38–50` (Economically Coherent)** | Shared engine-room/boardroom fluency, disciplined no-bids, strong lifecycle TCO margins. | **Stage 4 (Compounding):** Institutionalise 12-to-24-month business-case retros, paired field telemetry guardrails, and stable value-stream funding continuity. |

[[CAPTION:Table]] Progressive four-stage Utilitas adoption roadmap matched to diagnostic readiness score.

The same bands, on the 50-point scale:

```segments
title: Utilitas diagnostic score, out of 50
17 | 0 to 16 | Value-blind. Stage 1 | red
9 | 17 to 25 | Emerging numeracy. Stage 2 | amber
12 | 26 to 37 | Portfolio discipline. Stage 3 | blue
13 | 38 to 50 | Economically coherent. Stage 4 | green
```
[[CAPTION:Figure]] The four score bands and the stage to start with.

---

## Carving out an insulated 90-day Utilitas pilot

Where finance or commercial leadership still mandates single-point ROI spreadsheets across the wider business, prove *Utilitas* on **one insulated value stream or upcoming bid** over ninety days rather than debating templates in abstract:

1. **Bound one commercial bet:** Select one upcoming bid, new release, or high-warranty product line where a willing product or commercial partner wants better margin visibility.
2. **Protect a small discovery budget and slack:** Carve two days for working engineers to observe real field or customer use directly (`Chapter 6`) and keep pilot leads below `80–85%` task allocation so a 2-week `EVI` spike can run before commitments lock.
3. **Run three Stage 1 artefacts alongside legacy paperwork:** Deliver one four-point outcome brief, one 5-point Boundary & Ambiguity Gap Audit (with priced options), and one one-page range-based 8-bucket TCO sheet.
4. **Use Day-90 commercial evidence as proof:** Present concrete avoided exposure — priced integration options funded upfront, shoehorn traps rejected, or warranty/cloud TCO saved — so executives invite Stage 2 onto the next programme.

---

## Synchronising diagnostics across the trilogy (90-day sequence)

Each book's 26-question diagnostic stands alone (all three scored `0–50`), yet multi-pillar recovery works best when sequenced along the structural dependency order:

1. **Days 1–90 (Stabilise Load and Worth):** If *Firmitas* scores in the fractured/heroic range (`0–23 / 50`), run **Firmitas Stage 1** (honest conditional estimates, trigger-dated risks, sub-85% slack) *alongside* **Utilitas Stage 1** (`0–16 / 50`: direct field line of sight and weekly Cost of Delay) on one insulated pilot.
2. **Days 91–180 (Layer Venustas Breathing Room):** Once delivery commitments hold and commercial gaps are priced honestly, layer **Venustas Stage 1** (`0–16 / 50`: 3-hour daily maker blocks and `#1` hotspot extraction behind a host-compilable seam) while advancing *Firmitas* and *Utilitas* into Stage 2.
3. **Days 181+ (Compound all three pillars):** Advance all three frameworks together so delivery honesty, lifecycle economics, and architectural clarity reinforce one another (*Venustas*, Chapter 20).
