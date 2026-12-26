---
title: "Chapter 13: Commercial Structures and Surviving Rigid Procurement"
---

# Chapter 13: Commercial Structures and Surviving Rigid Procurement

Pay a decorator by the day, and slow work costs you money. Agree a fixed price before anyone has looked behind the wallpaper, and one of you is about to have a bad week. Neither of you has to be dishonest. The agreement decides who pays for the surprise.

Contracts encode economic incentives into law.

Sign a contract whose payment structure rewards the wrong behaviour, and even well-intentioned customer and supplier teams get pulled into adversarial value destruction. Sign an unhedged fixed-price tender around an ambiguous specification, and engineering inherits a losing financial equation on day one.

Utilitas equips engineering and commercial leaders to match contract structures to technical uncertainty - and, critically, provides a hard-headed survival playbook for public-sector and regulated tenders where procurement rules **forbid** two-stage agile contracts.

---

## Matching commercial models to technical uncertainty

Four primary commercial structures govern bespoke and platform engineering work. None is universally right; each fits a specific uncertainty and incentive profile:

| Contract Structure | How Risk Sits | Where It Works Well | Where It Destroys Value |
| :--- | :--- | :--- | :--- |
| **1. Single-Stage Fixed Price, Fixed Scope** | Supplier carries `100%` of estimation and ambiguity risk once signed. | Repeat deployments, mature hardware variants, or cleanly bounded specifications after discovery is complete. | Novel R&D or high-ambiguity integrations: triggers asymmetric gap disputes, defensive change notes, or supplier margin collapse. |
| **2. Pure Time & Materials (`T&M`)** | Customer carries `100%` of cost/duration variance; supplier bills hours spent. | Early exploratory research, specialist advisory, or embedded staff augmentation under strong customer governance. | Full product delivery without outcome skin-in-the-game: dulls supplier urgency to hit "good enough" and worries CFOs over uncapped spend. |
| **3. Two-Stage Discovery-Gated (`Recommended Default`)** | **Stage 1** (`4–8 wks` paid fixed/capped fee) funds joint specification, prototypes, and TCO/risk baseline; **Stage 2** prices delivery within narrow conditional bands (often with **target-cost pain/gain share**). | Complex physical-digital systems, custom integrations, and regulated platforms where real scope emerges through Phase 1 engineering. | Requires procurement maturity willing to contract Stage 1 without demanding a binding Stage 2 ceiling on day zero. |
| **4. Outcome / Fleet Availability Service (`Hardware-as-a-Service` / SLA)** | Supplier retains lifecycle TCO ownership and charges per monitored asset-year or verified availability outcome. | Long-lived industrial/infrastructure fleets where aligning supplier NRE with low 10-year field truck-rolls benefits both parties. | Requires strong balance-sheet working capital to finance upfront hardware manufacture before recurring cash inflows mature. |

[[CAPTION:Table]] Aligning commercial contract structures to engineering uncertainty and lifecycle incentives.

A few questions lead to the right row of that table.

```mermaid
flowchart LR
    A{"Is the scope clear<br>and proven?"} -->|Yes| F["Fixed price"]
    A -->|No| B{"Is it exploratory research<br>or specialist advice?"}
    B -->|Yes| T["Time and materials"]
    B -->|No| C{"Can the buyer accept<br>a paid discovery stage?"}
    C -->|Yes| D["Two-stage,<br>discovery-gated"]
    C -->|No| S["Fixed-price tender:<br>use the five disciplines<br>below, or no-bid"]
    F -.-> O{"Long-lived fleet and<br>working capital?"}
    D -.-> O
    O -.->|Yes| H["Consider an<br>availability service"]

    style F fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style T fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style D fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style S fill:#FCEBEB,stroke:#A32D2D,color:#791F1F
    style H fill:#EEEDFE,stroke:#534AB7,color:#3C3489
```
[[CAPTION:Figure]] Choosing a contract structure from the uncertainty in the work.

Notice the power of **Model 3 (Two-Stage Discovery-Gated with Target-Cost Pain/Gain Share)** and **Model 4 (Fleet Availability)** whenever commercial counterparts are open to rational negotiation:

- Under **Two-Stage Target-Cost**, if Stage 1 establishes a conditional target cost of `£1.20m` and joint collaboration delivers cleanly for `£1.04m`, customer and supplier split the `£160k` saving `50/50` (`£80k` rebate to buyer, `+£80k` bonus margin to supplier). Suddenly both sides have a direct financial incentive to eliminate gold-plating, unblock dependencies in hours, and close ambiguity early.
- Under **Fleet Availability**, the supplier pays for its own warranty truck-rolls and cellular retries - instantly curing Chapter 1's temptation to save `£1.75` on a battery that costs `£185` to replace in the rain.

---

## Surviving mandatory single-stage fixed-price tenders

"Use a two-stage contract" is sound advice until you bid into public infrastructure, defence procurement, utilities, or tier-one rail/automotive tenders where statutory procurement portals give you two choices: **submit a compliant fixed-price lump-sum bid by Friday at 17:00, or do not bid at all.**

Walking away from every fixed-price tender would shut down half the industrial engineering sector; signing unexamined fixed-price bids destroys margins and burns out teams. Surviving rigid procurement profitably requires **five non-negotiable commercial-engineering disciplines**. *Firmitas* Chapter 9 adds one rule that comes before all of them: the engineer who will own the work signs the bid too.

### 1. Fund targeted pre-bid falsifier spikes (`1%` to `3%` of bid value)

Never price novel physical, RF, power, legacy-interface, or certification constraints from slideware during a bid. Dedicate `5` to `15` days of senior engineering bench time during the tender window to test the one or two assumptions with the highest Expected Value of Information (Chapter 12). Discovering before submission that continuous cellular streaming violates winter solar physics lets you bid a viable edge-analytics architecture - or decline a poisoned contract - for pennies on the pound.

### 2. Submit a priced Assumption and Boundary Schedule inside the bid

Where tender clauses contain asymmetric ambiguity gaps (*"integrate with enterprise maintenance workflows"*, *"operate across all UK depot sites"*), **never leave the gap silent and hope for the best.** Attach a formal **Commercial Assumption & Boundary Schedule** directly tied to the offered price:

- State the exact testable baseline priced (`e.g. "Price includes signed REST/JSON alert interface per ICD-Draft-01 with 72h local buffer across up to 40,000 nodes"`).
- Pair every boundary exclusion with a **pre-priced optional rate card or option package** (`e.g. "Option P2: bespoke SAP PM connector +£82,000; Option P3: ATEX Zone 2 intrinsically safe variant +£145,000 NRE + £19/unit"`). Procurement evaluators appreciate transparent options far more than vague caveats, and post-award scope expansion converts cleanly into funded contract variations rather than unpaid disputes.

### 3. Price Expected Monetary Value (`EMV`) risk reserves explicitly above Most Likely cost

In a fixed-price contract, the customer is paying you an insurance premium to absorb delivery variance. If your conditional engineering estimate is `Optimistic = £850k`, `Most Likely = £1,000k`, `Pessimistic = £1,450k`, bidding `£1,000k` plus standard overhead **guarantees expected margin loss** because asymmetric tail risks pull mean cost toward `~£1,075k–£1,150k`.

Price a quantified **Risk Contingency Reserve** derived directly from the pre-bid risk register (`Sum of Probability x Cost Impact` across named technical and supply-chain risks), held visibly by programme governance (never stripped away by last-minute sales discounting without simultaneously cutting scope or tightening contractual assumptions).

```threshold
span: Below the floor | Red line: no-bid | red | 150
pin: Optimistic: £850k | amber
span: Hopeful | Needs everything to go well | amber | 150
pin: Most likely: £1,000k | red
span: Still short | Loses money on average | amber | 75
pin: From £1,075k | green
span: Expected cost | Price at least here, plus margin | green | 75
pin: To £1,150k | green
span: Tail risk | Hold a visible reserve | grey | 300
pin: Pessimistic: £1,450k | grey
span: Beyond | Not priced | grey | 110
```
[[CAPTION:Figure]] Why a bid at the most likely cost loses money on average: the long tail pulls the expected cost above it.

### 4. Flow down external dependency trigger dates into customer obligations

If your schedule depends on customer-furnished equipment, legacy protocol documentation, track-access test permits, or regulatory witness slots, bind those items as **Customer Dependencies with calendar dates** in the contract schedule: each week of customer furnish delay automatically extends milestone dates day-for-day and covers standing test-rig/team hold costs.

### 5. Enforce hard No-Bid red lines

The highest-return commercial decision an engineering business makes is **declining a bid whose economics cannot close honestly**. Establish board-backed **No-Bid Criteria** requiring explicit CEO/CFO written sign-off to override:

- Mandatory unverified physics or timeline below the `Optimistic (O)` engineering floor paired with uncapped liquidated damages.
- Refusal by procurement to accept any technical boundary definitions on open-ended third-party integrations.
- Negative expected lifecycle margin in the base case once realistic Risk Reserves, factory test, and warranty TCO are included, unless explicitly funded as a bounded strategic market-entry investment with capped exposure.

Letting a desperate competitor win a loss-making fixed-price trap preserves your best engineers for contracts that actually pay.
