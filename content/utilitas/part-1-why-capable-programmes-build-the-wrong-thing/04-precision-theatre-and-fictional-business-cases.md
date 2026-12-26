---
title: "Chapter 4: Precision Theatre and Fictional Business Cases"
---

# Chapter 4: Precision Theatre and Fictional Business Cases

If someone told you that it will be 14.37 degrees at noon on this day next year, you would not trust them more because of the decimals. You would trust them less.

Most corporate engineering investments begin with a spreadsheet that claims to know the future to two decimal places.

Cell `G42` announces a five-year Net Present Value of `£3,418,620.45`, an Internal Rate of Return of `26.8%`, and payback in `22.4` months. Finance checks the discount formula, challenges travel expenses by five thousand pounds, trims engineering contingency by ten percent to push IRR over the twenty-five-percent hurdle rate, and approves the gate.

Nobody in the room seriously believes the company knows Year-4 unit sales in continental Europe to within forty-five pence. Yet once the spreadsheet passes investment committee, those invented point numbers harden into contractual budgets, BOM ceilings, and headcount caps that govern engineering decisions for the next three years.

This ritual is **precision theatre**: using exact arithmetic on unexamined guesses to create the illusion of financial control while systematically hiding real economic risk.

---

## Why point-estimate spreadsheets misallocate capital

Financial formulas such as discounted cash flow are completely sound. What corrupts engineering business cases is feeding single-point fiction into those formulas across four predictable failure patterns.

### 1. Spurious precision masking massive input uncertainty

At the start of a new product or platform initiative, key inputs carry wide, asymmetric uncertainty:

- **Development duration and NRE** routinely span `-15%` to `+60%` until Phase 1 architectural and physical unknowns are retired.
- **Customer adoption speed and unit volume** routinely vary by a factor of two or three depending on procurement cycles, field reliability, and competitor moves.
- **Operational support and warranty rates** exhibit fat-tailed behaviour: one subtle environmental seal or cellular retry defect can multiply annual field cost fivefold.

Multiplying three single-point "most likely" guesses together does not produce a "most likely" financial return. Because engineering delays push revenue inflows later while expanding upfront cash outflow, asymmetric downside risks skew expected NPV sharply below the naive point calculation. Reporting `£3,418,620.45` instead of an honest range (`-£400k` downside to `+£4.1m` upside, sensitive primarily to launch quarter and annual field fault rate) hides the exact variables leadership should be managing.

### 2. Departmental budget silos: starving NRE to bloat lifecycle TCO

Most organisations budget capital/R&D expenditure, manufacturing cost of goods sold (`COGS`), cloud infrastructure, and field warranty/support under separate vice presidents with separate annual bonus targets.

That accounting partition creates perverse local optimisation on almost every hardware-software programme:

| Silo Decision Taken to "Save Budget" | Immediate Silo Winner | Downstream Lifecycle Loser (3–7 Year Cost) |
| :--- | :--- | :--- |
| Cut `£45k` of automated factory test-jig NRE | R&D Director hits annual cap-ex target | Manufacturing Operations pays `£320k` in manual bench test labour and escapes |
| Shave `£1.20` off flash/RAM headroom on `80,000` devices (`£96k` BOM saving) | Procurement / Product Margin target met at launch | Engineering & Support spend `£450k` splitting firmware builds and abandoning OTA features |
| Shoehorn ill-fitting legacy protocol stack to save `£110k` upfront development | Programme sponsor claims fast Gate 1 business case | Cloud & Field Ops pay `£580k` in excess cellular airtime, support tickets, and delayed variants |
| Defer `£30k` field fault-diagnostics & crash telemetry | Launch schedule looks two weeks shorter | Service team pays `£750k` in blind truck-rolls and "No Fault Found" unit swaps |

[[CAPTION:Table]] How departmental budget silos trade small upfront savings for large lifecycle losses.

The chart sets each saving against the bill that followed it.

```chart type=bar title="Saved now against paid later, £k" unit="k" colours=green,red
series: Saved now, Paid later
Factory test jig | 45 | 320
Memory headroom | 96 | 450
Legacy protocol stack | 110 | 580
Field diagnostics | 30 | 750
```
[[CAPTION:Figure]] The four silo decisions in the table above, drawn to one scale.

Because no single lifecycle owner holds the whole ten-year equation, the company congratulates itself on saving `£281k` while quietly signing up for `£2.1m` of avoidable downstream expense.

### 3. Sunk-cost momentum and the absence of kill criteria

Economic rationality cares only about **future incremental cash flows and capacity** from today forward; money already spent is gone regardless of what you decide next.

Organisations rarely behave that way. Once an executive sponsor has staked credibility on a `£1.5m` business case and spent `£900k`, discovering that customer willingness-to-pay has halved or unit manufacturing cost has doubled should trigger an immediate pause or cancellation. Instead, sunk spend is used as an argument to throw good capability after bad (*"we cannot stop now and write off £900k"*). Zombie initiatives stagger onward for years, starving high-value opportunities of the best principal engineers in the building.

### 4. Zero feedback loop between approved pitch decks and Year-2 reality

In *Firmitas*, we saw how organisations fail to learn from schedule overruns because post-mortems blame execution rather than governance commitments. Investment governance suffers an even quieter amnesia: **almost nobody audits approved business cases two years after launch.**

Once a product ships, finance tracks aggregate business-unit P&L, sales moves to next year's quota, and product managers write the next pitch deck using the exact same optimistic adoption curves and zero-maintenance assumptions that failed last time. Without an institutional loop comparing forecast cash-flow ranges, NRE, BOM, and support assumptions against actual field performance, business cases become creative writing exercises calibrated strictly to clear whatever hurdle rate the board demands.

---

## What honest engineering economics looks like instead

Replacing precision theatre does not require turning engineers into corporate accountants or building thousand-line Monte Carlo models nobody understands. It requires **Fermi and range-based economic honesty**:

1. **Back-of-the-envelope order-of-magnitude checks first.** Before writing a twenty-page proposal, check whether unit economics, power/bandwidth physics, factory test throughput, and addressable fleet volume close with comfortable margin across plausible best, likely, and worst cases.
2. **Whole-lifecycle cash-flow visibility across silos.** Put NRE, tooling, certification, unit BOM, factory test seconds, cloud/cellular op-ex, AI/automation verification overhead, support, warranty truck-rolls, and decommissioning into one shared lifecycle range.
3. **Explicit sensitivity drivers and pre-agreed kill triggers.** Identify the two or three assumptions that can swing the investment from profitable to loss-making, fund cheap early experiments to test those specific assumptions first, and write down in advance what evidence would cause the organisation to pivot or stop.

Chapter 5 brings the lessons of Chapters 1 to 4 together into the structural philosophy and twelve principles of *Utilitas*.
