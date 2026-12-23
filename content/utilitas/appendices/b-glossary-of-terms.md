---
title: "Appendix B: Glossary of Terms"
---

# Appendix B: Glossary of Terms

This glossary defines how economic, commercial, and customer-value terms are used across Utilitas. Where casual industry usage is vague or conflicting, the operational meaning defined below governs throughout this book.

---

## Asymmetric ambiguity gap

The structural divergence whereby customers silently interpret unstated specification gaps upward toward richer operational capability, commercial teams silently price the exact same gaps downward toward minimum effort and cost, and both overlook day-two field maintenance until deployment (Chapters 2, 7, and 13).

## Bill of materials (BOM)

The itemised list and unit procurement cost of silicon, passives, printed circuit boards, connectors, batteries, enclosures, and packaging required to manufacture one physical product unit (Chapters 9 and 14).

## Breakeven volume

The cumulative shipped and active unit volume at which discounted net operating contribution recovers upfront non-recurring engineering (`NRE`), tooling, and certification investment (`NPV = £0`). Used alongside scenario ranges to test commercial plausibility (Chapters 8 and 9).

## CD3 (Cost of Delay Divided by Duration)

A prioritisation score calculated by dividing an initiative's weekly **Cost of Delay (`£/week`)** by its remaining duration on the bottleneck resource (`weeks`). Sequencing scarce capacity from highest to lowest CD3 minimises total portfolio delay loss (Chapters 10 and 15).

## Cost of Delay (CoD)

The reduction in total lifecycle present value (`£/week`) caused by delaying the operational availability of a product, feature, or defect fix by one week. Quantifies the price of queues, slow decisions, and multitasking (Chapter 10).

## Customer line of sight

Direct, unmediated observation by working engineers of how end-users and field technicians install, operate, diagnose, and maintain systems in real operational environments (Chapters 2 and 6).

## Day-two operational reality

Everything that happens to a deployed system after day-one installation and demo: gloved commissioning in bad weather, intermittent backhaul, sensor fouling, remote fault triage, "No Fault Found" returns, certificate rotation, security patching, and unit replacement (Chapters 2, 7, and 9).

## Discount rate

The annual rate of return (`r`) representing an organisation's opportunity cost of capital and baseline business risk, used to convert future cash inflows and outflows into equivalent **Present Value (`PV`)** today (Chapter 8).

## Expected Monetary Value (EMV)

The probability-weighted average financial outcome across uncertain branches of a decision tree (`Sum of Probability x Cash Impact`), used to size contractual risk reserves and evaluate engineering trade-offs under uncertainty (Chapters 12 and 13).

## Expected Value of Information (EVI)

The maximum economic gain created by running an early spike, test, or field trial before making an irreversible decision - calculated as the expected value of the decision *with* spike information minus the expected value *without* it (Chapter 12).

## Fitness-for-purpose gate

The mandatory technical and non-functional threshold (power, memory, latency, environmental envelope, safety/security integrity) that any candidate internal or third-party asset must pass before entering economic comparison under **Reuse -> Rework -> Buy -> Build** (Chapter 11).

## "Good enough" ceiling

The quantified performance threshold above which further engineering optimisation, scale capacity, or polish generates zero marginal customer worth or lifecycle cost reduction, provided operational fitness, systemic quality, and maintainability are already satisfied (Chapters 3 and 6).

## Guardrail metric

A countervailing lifecycle or quality measure paired permanently with a headline commercial target (for example, pairing unit BOM margin at ship with 24-month field warranty cost) to prevent Goodhart's Law gaming (Chapter 16).

## Kill criteria

Objective, pre-committed market, unit-TCO, or forward-NPV thresholds written at Gate 1 under which an active programme will be paused, pivoted, or stopped cleanly without sunk-cost inertia or personal blame (Chapter 15).

## Net Present Value (NPV)

The sum of all incremental future cash inflows and outflows attributable to a decision, discounted back to today (`t = 0`) at the organisation's discount rate. Positive NPV indicates the investment earns more than the opportunity cost of capital (Chapter 8).

## No-bid red lines

Explicit board-backed commercial and physical criteria under which an organisation declines to submit a fixed-price tender because mandatory risk transfer, impossible schedules, or unpriced ambiguity yield negative expected return (Chapter 13).

## No Fault Found (NFF)

Field hardware units unbolted and returned under warranty that pass factory bench tests without hardware defect - usually caused by poor remote diagnostics, transient coverage blackspots, or ambiguous installation states (Chapters 2 and 9).

## Non-recurring engineering (NRE)

One-time upfront engineering, prototyping, test-fixture, and initial certification expenditure required to bring a product or capability to production readiness, independent of manufactured unit count (Chapters 8 and 9).

## One-way door

An architectural, tooling, or commercial commitment with high reversal cost and long duration impact (contrasted with a **two-way door**, which can be reversed cheaply behind a clean interface seam) (Chapters 11 and 12).

## Opportunity cost

The value of the best alternative outcome foregone when finite engineering capability or capital is committed to a chosen initiative (Chapters 8 and 15).

## Option value

The quantifiable economic benefit of preserving low-cost future flexibility - such as isolating a third-party modem or cloud service behind a narrow adapter interface so vendors or silicon can be swapped cheaply as volume or pricing shifts (Chapter 11).

## Precision theatre

Presenting single-point financial projections to spurious decimal precision (`e.g. NPV = £3,418,620.45`) atop wide engineering and market uncertainty, concealing downside exposure and key sensitivity drivers (Chapter 4).

## Quantified intent band

A four-anchor numeric specification (*Current Baseline*, *Minimum Acceptable Floor*, *Target Goal*, and *"Good Enough" Ceiling*) replacing vague qualitative adjectives in product charters (Chapter 6).

## Reuse -> Rework -> Buy -> Build

The ordered subsystem acquisition hierarchy in Utilitas: reuse existing verified assets first, rework cleanly second, buy commercial or mature open-source components third, and custom-build fourth - strictly gated at every step by technical fitness-for-purpose and full lifecycle TCO (Chapter 11).

## Shoehorning

Forcing an existing legacy component or third-party product into an operational, power, memory, or safety context it violates, under the unverified assumption that reuse saves money (Chapters 1 and 11).

## Sunk cost

Money, time, and effort already expended in the past that cannot be recovered regardless of future choices. Irrational in forward-looking investment governance yet powerful psychologically unless countered by explicit kill criteria (Chapters 4 and 15).

## Total Cost of Ownership (TCO)

The complete discounted lifecycle cost across all eight physical-digital buckets: upfront NRE, tooling/certification, unit BOM, factory test/provisioning time, connectivity/cloud op-ex, field support/warranty truck-rolls, sustaining compliance, and end-of-life retirement (Chapter 9).

## Two-stage discovery contract

A commercial structure in which Stage 1 funds bounded joint specification, prototyping, and risk/TCO baselining, enabling Stage 2 delivery to be contracted within narrow conditional bands (frequently paired with target-cost pain/gain share) (Chapter 13).

## Value hypothesis

A falsifiable statement linking a proposed capability to a measurable change in customer operational performance and economic worth, tested before locking expensive implementation details (Chapter 7).

## Value-stream funding

Allocating persistent cross-disciplinary engineering capacity to a long-lived product line or platform measured by ongoing customer and financial outcomes, avoiding the knowledge loss and startup friction of repeated short-term project disbandment (Chapter 15).
