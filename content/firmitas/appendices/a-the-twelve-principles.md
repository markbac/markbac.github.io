---
title: "Appendix A: The Twelve Principles"
---

# Appendix A: The Twelve Principles

Firmitas separates engineering delivery governance into three layers (Chapter 6):

1. **Philosophy** defines what matters and why. It is non-negotiable regardless of company size, commercial model, or regulatory burden.
2. **Framework** translates philosophy into governance structure: decision authority, conditional estimates, trigger-dated risk management, the three-phase delivery shell, and architectural guardrails.
3. **Process** governs local day-to-day execution across hardware, firmware, and software teams. Process varies by discipline and context, provided it honours the framework and never violates the philosophy.

The twelve principles below constitute the philosophy layer. They are reproduced here verbatim from Chapter 6 as a single reference for programme kick-offs, gate reviews, and leadership diagnostics.

---

## Summary of the twelve principles

### Principle 1: Engineering is a systems discipline

Engineering outcomes emerge from interacting systems - both the technical system being built and the organisational system building it. Optimising a single team, metric, or phase in isolation degrades whole-system performance. Local efficiency that damages end-to-end delivery health is failure, even when local activity rises.

### Principle 2: Engineering exists to deliver outcomes, not outputs - and the difference is always a leadership decision

Engineering exists to solve real problems reliably in operation and reduce total cost to develop and maintain over the system's life. Measuring velocity, ticket volume, or utilisation instructs teams to optimise activity at the expense of operational fitness. Choosing outcomes over outputs is always a leadership decision.

### Principle 3: A commitment not made by those who must keep it is a target with someone else's name on it

Handing a pre-signed date to an engineering team and asking how they will hit it does not create a commitment. A genuine commitment requires that those doing the work assess the scope, state the conditions, have named risks accepted, and build a realistic plan with adequate slack. Anything else remains accountable to whoever set the date.

### Principle 4: Delivery knowledge lives closest to the work

Those building, integrating, and testing the system hold the sharpest signal on feasibility, friction, and emerging risk. Governance must route technical and schedule decisions through that knowledge rather than overriding it from afar, removing barriers so teams close to the work can solve problems directly.

### Principle 5: Leadership owns the system, not the intention

Leaders cannot delegate responsibility for the environment they run. They own the authority boundaries, commercial pressures, incentives, and behaviours their system rewards. When capable teams repeatedly struggle, blaming individuals mistakes a leadership design flaw for an execution fault.

### Principle 6: Decisions are first-class engineering artefacts

Choices made in governance forums and architectural reviews shape programme outcomes more powerfully than individual lines of code. Significant decisions require explicit options, clear ownership, and preserved rationale so constraints remain visible and revisable as evidence changes.

### Principle 7: Flow matters more than utilisation

Busy systems stall; fully loaded systems shatter under routine variation. What matters is the steady, predictable movement of verified value from intent to operation. Queues represent ageing risk, waiting represents hidden cost, and excess work in progress (WIP) degrades quality and throughput alike.

### Principle 8: Slack is not waste - it is the capacity to improve

Deliberate reserve capacity allows teams to absorb inevitable surprises, retire technical friction, and improve their tools without heroics. Stripping out slack for short-term utilisation trades immediate busyness for chronic delay, fragile platforms, and exhausted staff.

### Principle 9: Quality is a system property, not an inspection activity

Quality cannot be tested into an ill-conceived product at the end of a schedule. It arises from testable requirements, sound interfaces, short feedback loops, and realistic pacing that reduce day-to-day engineering friction while strengthening delivery confidence. Late defect discovery signals upstream system failure, not merely a missed test.

### Principle 10: Short-term optimisation is a leadership choice - the cost is real, delayed, and paid by people who had no say in the decision

Compressing schedules, deferring risk resolution, or cutting engineering verification never eliminates cost; it transfers cost with interest into rework, production incidents, and long-term maintenance burden paid by teams downstream. Leadership owns that transferred bill whether the project ledger records it or not.

### Principle 11: Failure is information - misattributed failure is poison

Diagnosing the structural root of an overrun strengthens the organisation; blaming delivery teams for unachievable governance commitments teaches people to hide risk next time. Post-failure attribution that protects governance assumptions actively destroys institutional learning.

### Principle 12: Your people are your most significant investment - trust and respect their judgement or destroy what you spent years building

Delivery capability, architectural memory, and sound engineering judgement live in people, not in process binders. Management exists to build capability, establish clear context, and remove barriers - never to erect them. Overriding and burning out experienced engineers liquidates the primary asset an engineering organisation possesses.

---

## Governance cross-reference table

| Principle | Primary Part Two chapters | Core governance instrument | Warning sign of violation |
| :--- | :--- | :--- | :--- |
| **1. Systems discipline** | Chapters 7, 14, 17 | End-to-end delivery shell and boundary ownership | Teams hit local targets while system integration slips |
| **2. Outcomes over outputs** | Chapters 11, 18, 21 | Testable specification and operational fitness metrics | High ticket velocity paired with rising field defects |
| **3. Owned commitments** | Chapters 8, 9 | Conditional three-point estimate and assumption schedule | Pre-signed commercial dates treated as engineering plans |
| **4. Knowledge closest to work** | Chapters 8, 16, 17 | Calibrated trust (`Competence + Context + Clarity`) | Architecture or schedule dictated without practitioner input |
| **5. Leadership owns the system** | Chapters 7, 19 | Barrier-removal cadence and risk acceptance sign-off | Recurring cross-programme failures blamed on execution |
| **6. Decisions as artefacts** | Chapters 13, 16 | Architecture Decision Records (ADRs) and gate records | Revisiting settled choices or forgetting why constraints exist |
| **7. Flow over utilisation** | Chapters 12, 14, 18 | Portfolio WIP limits and queue-depth tracking | Engineers assigned across three or more concurrent projects |
| **8. Slack as capacity** | Chapters 9, 12 | Explicit schedule contingency and protected improvement capacity | Routine minor surprises trigger immediate overtime or slippage |
| **9. Systemic quality** | Chapters 11, 13, 15 | Requirement Breakdown Structure (RBS), Interface Control Documents (ICDs), and continuous verification | Defect surges during late integration or validation |
| **10. Cost of short-termism** | Chapters 13, 18 | Deliberate technical debt register with four conditions | Unrecorded shortcuts accumulating in core modules |
| **11. Failure as information** | Chapters 10, 19, 21 | Trigger-dated risk register and systemic post-mortems | Amber status held until failure becomes undeniable |
| **12. Stewardship of people** | Chapters 8, 17, 23 | Sustainable pacing, peer-to-peer ownership, and capability risk tracking | Quiet disengagement and departure of senior technical staff |

[[CAPTION:Table]] Cross-reference of the twelve Firmitas principles to chapters, instruments, and warning signs.
