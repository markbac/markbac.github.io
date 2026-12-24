---
title: "Chapter 9: Commitments, Estimates, and Honest Plans"
---

# Chapter 9: Commitments, Estimates, and Honest Plans

Chapter 1's programme failed twice before month two: first when a fourteen-month contract date was signed without engineering assessment, and second when a seventeen-month most-likely estimate arrived at week three and was set aside to preserve that date.

Closing the accountability loop diagnosed in Part One requires unambiguous rules for how estimates are produced, what turns an estimate into a genuine commitment, what to do when a commercial date has already been signed, and how to bid fixed-price work without planting a predictable failure at contract signature.

---

## Commercial targets versus delivery commitments

A **delivery commitment** is an explicit promise, owned jointly by those doing the work and those governing the programme, to deliver a defined outcome within an agreed range based on an honest assessment of scope, conditions, and risk.

Most dates called commitments in organisations are actually **commercial targets** - dates driven by market windows, client schedules, investor milestones, or tender deadlines before technical scope is understood. Commercial targets are a normal part of business life; clients and boards need planning horizons. Trouble starts when a commercial target is treated as an unconditional engineering promise rather than a hypothesis to be tested against reality.

When an honest engineering estimate diverges from a commercial target, the estimate has not failed; it has done its job by making the gap visible while options remain open. Suppressing that gap produces a fictional plan. Managing that gap - through scope staging, risk reduction, targeted investment, or early client negotiation - turns wishful thinking into governance.

Principle 3 is uncompromising: a commitment not made by those who must keep it is a target with someone else's name on it. Handing a reverse-engineered Gantt chart to a technical lead and asking *"can we make this work if everything goes cleanly?"* extracts compliance, not a commitment.

---

## Producing honest conditional estimates

Reliable estimation requires three structural conditions:

1. **Estimators close to the work.** Estimates produced by proxy - by project managers, sales teams, or executives extrapolating loosely from past projects - miss interface seams and non-functional effort. Those building and verifying the system must size the work; where scope is still too raw to size narrowly, an explicit wide range is the only honest output.
2. **Full system and operational context.** Sizing functional code in isolation from hardware dependencies, regulatory evidence, test-rig qualification, and field deployment produces prototype estimates. Estimators need sight of the whole system boundary.
3. **Psychological and governance safety.** If governance treats every estimate as an opening bid to be haggled down, estimates rapidly become defensive fiction.

### The three-point conditional estimate

Single-point dates strip away the uncertainty governance most needs to understand. Firmitas requires **three-point estimates paired explicitly with conditions and named risks** (see Appendix C for the standard instrument):

- **Best case (with enabling conditions):** The fastest realistic duration if every stated enabling condition holds - for example, *12 months if the client signs off interface specification rev B by week 4, the supplier stack passes independent bench verification by week 6, and the integration rig is qualified by month 3*. Without its conditions, a best-case figure is a wish, not an estimate.
- **Most likely (the planning baseline):** Realistic professional judgement accounting for normal integration friction, review cycles, and routine variation. This is the baseline against which the programme plan and resourcing are built.
- **Worst case (priced named risks):** The schedule and cost consequence if specific, named high-impact risks materialise - connecting the estimate directly to the risk register rather than adding arbitrary percentage padding.

Because the estimate and the risk register describe the same reality, **accepting an estimate requires accepting its attached risk register and funding the decisions needed to hold the conditions**. Extracting the number while filing the conditions invalidates the baseline on day one.

```threshold
span: Not credible | Faster than the best case | grey | 12
pin: Best: 12 | green
span: Best case | Conditions need owners | amber | 2
pin: Target: 14 | red
span: The gap | A board decision | red | 3
pin: Likely: 17 | blue
span: Priced named risks | What it costs if they happen | amber | 5
pin: Worst: 22 | grey
span: Not priced | Re-estimate | grey | 3
```
[[CAPTION:Figure]] Chapter 1's estimate against its contract date, in months. The three months between the target and the baseline are a decision for the board.

---

## Building plans forward, not backward

A genuine plan is built **forward from most-likely estimates**, never backward from a wished-for end date. Four properties distinguish a real engineering plan from schedule theatre:

- **Most-likely task sizing:** Tasks reflect realistic effort rather than best-case compression.
- **Explicit slack:** Reserve capacity is visible at phase boundaries and integration points to absorb normal engineering variation without cascading delay.
- **Live linkage to risk triggers:** If a named risk breaches its trigger date without resolution, the plan shows immediately which milestones move and by how much.
- **Drama-free revisability:** A plan models current understanding of the future. When evidence changes, updating the baseline promptly is basic competence, not a confession of failure.

---

## Protocol when a commercial date is already signed

In an ideal sequence, engineering sizes the work before any external date is promised. In real organisations, senior engineers and programme leads regularly inherit dates already signed in contracts or announced to boards. Pretending that never happens leaves practitioners defenceless when they need structure most.

When handed a pre-signed commercial date, Firmitas mandates a strict five-step protocol - **zero reverse-engineered schedules, zero silent quality cuts, and zero false optimism**:

1. **Conduct a time-boxed discovery baseline immediately.** Within the first two to four weeks, the delivery team maps requirements, interfaces, test infrastructure, and unknowns, producing an honest conditional three-point estimate and risk register regardless of the signed date.
2. **Keep the engineering baseline and commercial target visibly separate.** Never overwrite the most-likely plan to make the spreadsheet match the contract date. Record the signed date as the *commercial target*, keep the *engineering baseline* honest, and log any schedule gap between them immediately as a red programme risk or open issue.
3. **Present governance with costed, actionable options.** Never bring leadership a bare refusal; bring the factual baseline alongside every viable lever to narrow or manage the gap:
   - *Scope staging:* Deliver a minimum viable or core contractual subset by the target date, with secondary capabilities in a formally agreed follow-on release.
   - *Targeted risk retirement:* Fund immediate parallel spikes, early test-rig procurement, or specialist support where parallelisation genuinely shortens the critical path without violating Brooks's Law.
   - *Early commercial renegotiation:* Open a factual conversation with the client at month one - when credibility is high and trade-offs exist - rather than waiting for an undeniable breach at month six.
   - *Explicit risk acceptance:* If executive leadership chooses to hold the external date while retiring risks toward best case, record that choice formally in the gate log with clear trigger dates at which rebaselining or client notification becomes automatic.
4. **Protect verification and non-functional integrity.** Refuse to close schedule gaps by quietly deleting integration time, hardware-in-the-loop qualification, or design reviews. Any reduction in verification scope must be signed off explicitly by the executive risk owner.
5. **Rebaseline on trigger breach.** When an enabling condition misses its trigger window (for instance, client specification sign-off slips past week five), update the forecast immediately rather than hoping late-stage heroics will recover lost months.

```bpmnt
pool Programme with a pre-signed date
  lanes Delivery team, Governance board
  lane Delivery team
  start Signed date inherited
  task Run a two to four week discovery baseline
  task Record target and baseline separately
  xor Is there a gap?
    yes:
      task Log the gap as a red risk
      task Present costed options
      lane Governance board
      task Choose and record an option
    no:
      task Confirm the baseline
  lane Delivery team
  task Deliver with verification protected
  xor Trigger missed?
    yes:
      task Rebaseline at once
      -> Present costed options
    no:
      end Outcome delivered
```
[[CAPTION:Figure]] The five-step protocol for a date that was signed before engineering was asked.

---

## Bidding fixed-price tenders honestly

Better still is preventing unvalidated commercial gestures before contract signature. Fixed-price procurement is routine across industrial, infrastructure, defence, and regulated sectors; winning sustainable business in those markets requires a disciplined **fixed-price tender playbook**:

1. **Mandatory pre-bid technical spikes on novel seams.** Whenever a bid depends on an unproven third-party component, a tight power or latency budget, or an unfamiliar protocol profile, run a short time-boxed spike during the bid phase or price a paid discovery phase (*Phase 0*) before locking fixed-price build commitments.
2. **Explicit contractual assumption schedules.** Every fixed-price bid must attach a numbered schedule of technical, dependency, and client-turnaround assumptions (for example, *"Client supplies verified emulator and signs ICD within 15 working days of kick-off; delays extend milestone dates day-for-day"*). Unstated assumptions hurt the supplier; contracted assumptions govern change control fairly.
3. **Contingency matched to cone width.** Price commercial risk reserves explicitly from the gap between the most-likely and worst-case estimates. Stripping risk contingency out of a fixed-price bid to win on headline price while leaving technical uncertainty untouched guarantees margin destruction.
4. **Joint engineering and commercial bid sign-off.** No tender leaves the building with a binding schedule or fixed price without formal sign-off from the engineering authority who will own delivery.
5. **Hard no-bid criteria.** Walk away - formally and early - when three conditions coincide: scope remains materially ambiguous or unbounded, the client refuses to contract a Discovery phase or assumption schedule, and fixed-price liquidated damages or immovable dates transfer unquantifiable risk onto delivery. Winning an undeliverable contract is slower commercial suicide than losing the bid.

---

## Rubber-stamped versus genuine commitment at week three

Returning to Chapter 1's week-three board review shows how these rules change action on the ground:

| Dimension | Rubber-stamped commitment (Chapter 1) | Genuine Firmitas commitment |
| :--- | :--- | :--- |
| **Baseline adopted** | 14-month contract date enforced without conditions | 17-month most-likely baseline governed openly alongside 14-month commercial target |
| **Red Risk 1: Interface ambiguity** | Noted; team told to mitigate | Programme Director assigned client resolution by week 5; miss triggers formal rebaseline |
| **Red Risk 2: Supplier component** | Noted; supplier assurances assumed | Technical Director funded to complete independent bench check by month 2; fallback spike authorised |
| **Red Risk 3: Test rig lead time** | Deferred; ordered in month 5 | Capital approved in the meeting; 12-week order placed within 5 days for month-4 readiness |
| **Accountability** | Diffused downward onto execution | Shared explicitly: engineering owns execution; board owns cleared conditions and commercial gap |

[[CAPTION:Table]] Contrast between rubber-stamped schedule enforcement and conditional commitment acceptance at week three.

---

## The commitment rule

An estimate states what the evidence says the work requires. A plan maps how that work flows with honest slack and risk triggers. A commitment binds delivery and leadership together around accepted conditions. Keep those three distinct, govern commercial gaps in the open, and refuse bids that demand fiction as the price of entry.
