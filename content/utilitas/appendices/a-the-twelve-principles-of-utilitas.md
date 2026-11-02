---
title: "Appendix A: The Twelve Principles of Utilitas"
---

# Appendix A: The Twelve Principles of Utilitas

Utilitas operates across three layers (Chapter 5):

1. **Philosophy** defines the non-negotiable truths of customer worth, "good enough" pragmatism, uncertainty, and whole-lifecycle economics.
2. **Framework** translates those truths into repeatable decision instruments: four-point outcome bands, boundary gap audits, range-based cash-flow and Total Cost of Ownership (TCO) models, Cost of Delay (`CD3`), fitness-gated *Reuse -> Rework -> Buy -> Build*, and portfolio kill criteria.
3. **Process** adapts cadence and worksheet detail to match company scale, commercial model, and consequence of error (Appendix D).

The twelve principles below reproduce Chapter 5 verbatim for bid reviews, Gate 1 business-case checks, and portfolio allocation sessions.

---

## Summary of the twelve principles

### Principle 1: Engineering is an economic discipline

Every architectural, hardware, firmware, verification, and schedule choice alters cash flows, risk exposure, and future options across the product's life. Ignoring economics does not keep engineering pure; it merely hands economic trade-offs to people who cannot see their technical consequences.

### Principle 2: The customer is not the business - value is proved only in operational use

Revenue recognises what a buyer signed; value measures whether the product actually solves the user's and maintainer's problem in real operational conditions. Engineering requires a direct, unmediated line of sight to day-one and day-two field reality.

### Principle 3: Unstated requirement gaps are always filled asymmetrically

Where specifications leave ambiguity, customers naturally assume greater capability while the business prices minimal effort, and neither side prices day-two maintenance. Closing and pricing assumption gaps before commitment is cheaper than litigating them after launch.

### Principle 4: Perfection does not exist - once requirements, quality, and maintainability are met, "good enough" wins

Time and engineering attention are finite capital. Polishing commodity infrastructure or chasing theoretical generality past verified fitness-for-purpose burns market windows and starves high-value problems of talent.

### Principle 5: Faster is rarely cheaper, and technical debt is never free

Compressing realistic schedules or cutting engineering foundations transfers cost with high interest into manufacturing friction, field incidents, warranty truck-rolls, and paralysed future velocity. Off-ledger debt remains a real financial liability whether accounting spreadsheets show it or not.

### Principle 6: Total cost of ownership spans the entire physical and digital lifecycle

Evaluating upfront non-recurring engineering (NRE) or unit bill of materials (BOM) in isolation systematically optimises one departmental silo at the expense of the enterprise. Honest economics weighs NRE, BOM, factory test, certification, cloud/comms op-ex, support, field replacement, and decommissioning together.

### Principle 7: Honest ranges beat four-decimal fiction

Economic forecasts cannot be more precise than the engineering and market assumptions feeding them. Range-based estimates, sensitivity bounds, and breakeven thresholds inform sound investment choices; four-decimal point projections manufacture false certainty.

### Principle 8: Time has a quantifiable price - Cost of Delay governs priority

Waiting in queues, splitting teams across excess portfolio work in progress (WIP), or deferring a critical test rig carries a concrete weekly financial burn. Knowing Cost of Delay turns heated opinions over schedules and expediting spend into calm arithmetic.

### Principle 9: Reuse -> Rework -> Buy -> Build - strictly gated by fitness for purpose

Never reinvent commodity wheels, yet never shoehorn an ill-fitting legacy or third-party system on the unverified assumption that reuse saves money. Every option must clear fitness-for-purpose first and compete across full lifecycle TCO, in-house skill reality, and strategic horizon.

### Principle 10: Information has economic value when it reduces expensive uncertainty

Before locking irreversible capital, tooling, or fixed-price contracts, spending a small, bounded sum on a technical spike, field trial, or prototype buys down massive tail risk. Discovery is risk-reduction investment, not delay.

### Principle 11: Sunk costs are irrelevant - capital belongs to future outcomes, backed by explicit kill criteria

Past spend justifies nothing on its own. Healthy portfolios cap active WIP to match real team capacity and pause or stop initiatives cleanly when invalidated assumptions push future returns below opportunity cost.

### Principle 12: Those closest to the technical and operational work hold vital economic signals - align context, don't dictate

Executives hold portfolio strategy and capital constraints; engineers and field staff see physical limits, integration friction, and operational failure modes first. Sustainable returns emerge when management shares transparent economic context, removes barriers, and trusts informed teams to co-design trade-offs.

---

## Governance cross-reference table

| Principle | Primary Part Two chapters | Core Utilitas instrument | Warning sign of violation |
| :--- | :--- | :--- | :--- |
| **1. Economic discipline** | Chapters 8, 9, 16 | Range-based cash-flow & CFO proposal sheet | Architecture pitched in purely technical jargon |
| **2. Customer != business** | Chapters 6, 7 | Field observation protocol & day-two workflow spec | Zero engineers have visited an operational site |
| **3. Asymmetric gaps** | Chapters 7, 13 | 5-point Boundary & Operational Gap Audit | High-level integration clauses signed without ICD bounds |
| **4. Pragmatic "good enough"** | Chapters 6, 14 | Four-point outcome band (*Floor* to *Ceiling*) | Custom-building commodity tools or `100x` unneeded scale |
| **5. Debt is never free** | Chapters 9, 16 | "Do Nothing" cash-bleed baseline calculation | Skipping factory test hooks or field telemetry to hit a date |
| **6. Whole-lifecycle TCO** | Chapters 9, 14 | Eight-bucket physical-digital TCO model | Saving £1 on BOM/NRE while adding £8 to factory/warranty cost |
| **7. Ranges over fiction** | Chapters 8, 12 | `P10 / P50 / P90` NPV table & breakeven volume | Single-point `£2,418,612.43` spreadsheet hurdles |
| **8. Cost of Delay** | Chapters 10, 15 | Weekly `CoD` (`£/wk`) & `CD3` ranking | Three-week procurement delay to save £500 on critical-path PCBs |
| **9. Fitness-gated Reuse->Build** | Chapter 11 | *Reuse -> Rework -> Buy -> Build* evaluation canvas | Legacy daemon shoehorned across incompatible power/safety constraints |
| **10. Value of information** | Chapters 12, 13 | Expected Value of Information (`EVI`) timeboxed spike | Cutting steel tooling or signing fixed price before testing top unknown |
| **11. Sunk cost & kill gates** | Chapter 15 | Bottleneck WIP cap & pre-agreed Kill/Pivot triggers | Zombie projects funded because "we already spent £1m" |
| **12. Shared economic context** | Chapters 14, 17 | Cross-discipline System Allocation Workshop | Secret pre-squeezed BOM/date targets handed down without context |

[[CAPTION:Table]] Cross-reference of the twelve Utilitas principles to chapters, instruments, and warning signs.
