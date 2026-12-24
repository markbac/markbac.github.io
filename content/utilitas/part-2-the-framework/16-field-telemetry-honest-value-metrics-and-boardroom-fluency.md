---
title: "Chapter 16: Field Telemetry, Honest Value Metrics, and Boardroom Fluency"
---

# Chapter 16: Field Telemetry, Honest Value Metrics, and Boardroom Fluency

Approving an investment range at Gate 1 is a hypothesis. Only field operation proves whether the product actually generated customer worth and lifecycle profit.

Yet in most organisations, measurement breaks in two places at once: internal dashboards track curated activity theatre (story points, burndown slopes, percentage of features shipped) that say nothing about commercial worth, while engineering leaders struggle to translate vital technical investments - retiring brittle debt, upgrading test rigs, fixing field diagnostics - into language a Chief Financial Officer (`CFO`) can approve alongside competing business proposals.

This chapter closes the economic feedback loop across field value telemetry, anti-Goodhart metric design, and engine-room-to-boardroom financial fluency.

---

## Separating delivery-health signals from value-outcome telemetry

Keep two measurement planes cleanly distinct so neither corrupts the other:

1. **Delivery system health (*Firmitas*, Chapter 21):** Tracks whether engineering work flows cleanly without overload. Never rely on sprint burndown charts or individual velocity targets - both are effortlessly curated to keep managers happy while hiding risk. Track **context-switching / active WIP per engineer**, **queue wait times & decision latency**, **escaped defect rates**, and **conditional estimate-versus-actual deltas** used strictly for systemic learning.
2. **Operational & economic value outcomes (*Utilitas*):** Tracks whether deployed products solve real customer problems inside projected lifecycle TCO.

| Vanity / Activity Metric (Misleading) | Honest Utilitas Value & TCO Telemetry |
| :--- | :--- |
| "12,000 sensor units shipped to customer warehouse" | **Verified active fleet ratio:** `%` of shipped units commissioned and delivering valid telemetry after 90 days |
| "Alert webhook endpoint delivered on schedule" | **Actionable signal precision:** True maintenance interventions triggered vs muted/ignored alarms per 1,000 unit-days |
| "Unit BOM held under £38.50 target" | **Realised lifecycle cost per active unit-year:** Amortised BOM + factory test minutes + cellular/cloud burn + RMA/warranty visits |
| "24 roadmap features released this year" | **Year-2 Cash-Flow Audit:** Realised net contribution and operational savings compared directly against the Gate 1 downside-to-upside proposal range |

[[CAPTION:Table]] Replacing shipped-output vanity counts with verified field and lifecycle value telemetry.

Instrumenting products from Phase 1 (within customer privacy and security boundaries) to report commissioning duration, battery/radio duty-cycle health, reboot/fault causes, and feature usage turns post-launch product strategy from guesswork into empirical engineering.

---

## Defeating Goodhart's Law with paired guardrail metrics

Charles Goodhart's observation holds across every commercial and engineering KPI: **the moment a single measure becomes a high-stakes target, rational people optimise the number at the expense of the underlying system.**

- Reward procurement solely on **unit BOM reduction**, and warranty truck-rolls explode.
- Reward sales solely on **gross booked contract revenue**, and unpriced custom ambiguity swamps engineering.
- Reward product teams solely on **time to initial launch**, and factory test fixtures and day-two diagnostics get jettisoned.

Utilitas protects outcome metrics by **always pairing primary commercial targets with countervailing lifecycle guardrails**:

- Pair **Unit Gross Margin at Ship** with **24-Month Warranty / NFF Return Cost per Unit**.
- Pair **Time to Market / CD3 Capture** with **Post-Release Defect Escape & Sustaining Rework Share (`<= 15%` capacity)**.
- Pair **Booked Deal Revenue** with **Realised Contribution Margin at Gate 3 + 12 Months** (clawing back sales incentives when unapproved scope promises destroy contract profitability).

---

## Engine room to boardroom: writing CFO-ready engineering cases

Architects and engineering managers frequently lose funding battles for technical debt retirement, test automation, or legacy replacement because they pitch in **internal engineering nouns**:

> *"Our monolithic ingestion service and Rev A test scripts have high cyclomatic coupling and brittle mocks; we need four engineers for ten weeks to refactor them."*

To a CFO comparing that request against hiring two sales directors or funding a customer feature worth `£400,000`, the engineering pitch sounds like aesthetic self-indulgence (`Blind Spot 1`).

Translate the exact same reality into a **one-page Risk-Adjusted Cash-Flow Proposal** (honouring the register facts already captured in *Firmitas*, Chapter 13):

1. **State the baseline "Do Nothing" cash burn (status quo is never `£0`):**
   - Current coupling adds `3.5 weeks` of regression delay to every quarterly customer release (`4 x 3.5 wks x £18k/wk CoD = £252k/yr` lost velocity) *plus* consumes `1.5 FTE` permanently on manual triage (`£135k/yr`), plus carries a `25%` annual probability of a major SLA outage penalty (`0.25 x £300k = £75k/yr expected risk`). **Status-quo annual bleed: `~£462,000/yr`.**
2. **Price the bounded intervention honestly in ranges:**
   - **Outflow:** `4 engineers` for `8 / 10 / 13 weeks` (`-£72k` to `-£117k` NRE, `P50 = -£90k`), isolated strictly to the top three change hotspots (`80%` of friction for `20%` of effort - never a vague open-ended "Big Rewrite").
3. **Show net present return and payback window:**
   - Cutting release friction by `70%` and freeing `1.0 FTE` recovers **`£260k` to `£340k` per year** (`base case = £300k/yr`).
   - **Payback period: `< 4.5 months`; 3-Year NPV at `12%`: `+£630,000`.**
4. **Commit to a verifiable post-investment metric:**
   - *"Within two releases of completion, end-to-end release regression duration drops from 18 days to <= 4 days and unplanned triage drops below 0.5 FTE."*

Presented with honest status-quo bleed, bounded cost ranges, four-month payback, and a measurable operational test, good finance directors become engineering's strongest allies in the room.

```chart type=waterfall title="The yearly cost of doing nothing, £k" unit="k" height=300
Slow releases | +252 | red
Manual triage | +135 | red
Outage risk | +75 | red
Every year | =462
```
[[CAPTION:Figure]] Step 1 of the proposal as a picture. Doing nothing has a price.

---

## Institutionalising the 18-month business-case retro

Close Chapter 4's learning gap with one lightweight semi-annual habit: every six months, review products that passed `12` to `24` months in the field against their original Gate 1 three-point proposal sheet. No blame, no theatre - simply ask: *Were our volume, BOM, factory test, cellular/cloud, and support ranges calibrated accurately, and what assumption caught us out?* Within two cycles, precision theatre evaporates and institutional economic judgement compounds.

Part Two is complete. Part Three (`Chapters 17–20`) addresses what it takes humanly and organisationally to make *Utilitas* stick across commercial and engineering teams.
