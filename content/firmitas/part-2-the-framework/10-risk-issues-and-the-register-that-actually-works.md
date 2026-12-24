---
title: "Chapter 10: Risk, Issues, and the Register That Actually Works"
---

# Chapter 10: Risk, Issues, and the Register That Actually Works

The risk register in Chapter 1 contained accurate engineering signal: three specific red items named, priced, and presented at week three. It failed not because its contents were wrong, but because the surrounding governance forum treated it as a compliance log rather than a decision instrument.

Across engineering organisations, the most common risk management failure is not missing risks; it is recording accurate risks inside a system that files them and moves on to task status. This chapter defines how to structure and govern separate risk and issues registers so they generate timely decisions rather than audit paperwork.

---

## Separating risks from issues

Most programme registers blur two fundamentally different states: **risks** and **issues**.

- A **risk** is an uncertain future condition that, if it occurs, alters the programme's ability to meet its baseline. It has a likelihood, a priced impact on the conditional estimate, and a finite **trigger window** within which preventive action remains cheap.
- An **issue** is a present fact already affecting the programme. Its probability is 100 percent. Rating its likelihood or writing "mitigation plans" hides the truth that the consequence has arrived and demands an active **resolution plan** plus immediate baseline adjustment.

Keeping materialised problems inside a risk register lets programmes drift silently from potential trouble into active delay without ever acknowledging the transition. Firmitas separates the two explicitly (templates for both appear in Appendix C).

---

## The six fields of an actionable risk entry

A Firmitas risk entry is a structured decision request, never a vague category label. Every entry requires six fields:

1. **Specific, bounded description.** Never write *"integration risk"* or *"supplier risk"*. State the exact technical or commercial condition, its mechanism, and its consequence: *"The third-party wayside telemetry library has not been verified against our deterministic failover timing profile. If bench verification fails, replacing the stack requires a four-week redesign, shifting the baseline toward worst case."*
2. **Likelihood with brief rationale.** High, medium, or low, backed by a one-sentence factual basis so ratings cannot be softened merely to calm a board pack.
3. **Explicit estimate impact.** Exactly how many weeks, how much cost, or which capability threshold moves if the risk materialises - linked directly to the gap between the most-likely and worst-case estimates from Chapter 9.
4. **Single named owner.** One accountable person - never a committee or department - responsible for driving mitigation, watching the trigger window, and escalating before the window shuts.
5. **Concrete mitigation or decision plan.** Specific actions, owners, and dates. *"Work closely with supplier"* is wishful prose; *"Technical Lead completes independent bench test against failover profile by end of week 6; if non-compliant, Architecture Lead presents fallback options at week-7 review"* is an actionable plan.
6. **Trigger date or condition.** The hard date at which the window for low-cost prevention closes. If a risk reaches its trigger date unresolved, escalation to the programme governance forum is automatic - designed into the cadence rather than left to personal courage.

---

## The five fields of an issue entry

Once a risk materialises - or an unanticipated blocker strikes - it closes on the risk register and opens immediately on the **issues register** with five mandatory fields:

1. **Factual statement of what has occurred and its live impact.** For example: *"Wayside sensor integration testing began on day one of month five and failed three deterministic failover checks assumed from supplier datasheets, blocking firmware qualification and adding two weeks to integration."*
2. **Root mechanism (for learning, not blame).** Whether the issue stemmed from an unacted risk, an ambiguous requirement, an untested assumption, or an unforeseen external failure. Distinguishing unacted risks from genuine surprises tells leadership whether its governance loop is working.
3. **Named owner with resolution authority** (or a direct executive sponsor where action crosses team or commercial boundaries).
4. **Committed resolution sequence** with concrete steps, named owners, and completion dates.
5. **Immediate impact on the programme baseline.** Schedule, budget, or scope consequences reflected immediately in the live plan rather than held back until month-end reporting.

```mermaid
stateDiagram-v2
    direction LR
    state "Open risk" as Open
    state "Escalated to governance" as Escalated
    state "Active issue" as Issue
    state "Risk closed" as Closed
    state "Issue resolved" as Resolved
    [*] --> Open: Six fields complete
    Open --> Closed: Mitigated before the trigger date
    Open --> Escalated: Trigger date reached
    Open --> Issue: Risk materialises
    Escalated --> Open: Decision made, new trigger date
    Escalated --> Issue: Risk materialises
    Issue --> Resolved: Resolution verified, baseline updated
    Closed --> [*]
    Resolved --> [*]
```
[[CAPTION:Figure]] The life of a register entry: a risk is closed, escalated on its trigger date, or promoted to an issue. It never sits still.

---

## Governing by exception through the register

Senior leadership should govern delivery programmes primarily through the **risk and issues register**, never through granular task trackers or traffic-light summaries.

Day-to-day task completion belongs to the delivery team. Senior management's job is maintaining the conditions under which tasks can succeed: clearing cross-programme bottlenecks, approving capital, engaging client executives, and owning trade-offs beyond team authority. A board meeting that spends forty-five minutes reviewing completed milestones and five minutes noting red risks at the end of the agenda has inverted its purpose.

Functional **management by exception** rests on three rules:

- **Explicit escalation thresholds.** Teams know precisely which cost, schedule, interface, or trigger-date breaches escalate automatically to the board, avoiding both defensive over-escalation and silent hoarding of trouble.
- **Prompt decision turnaround.** An escalated blocker left unanswered for a fortnight teaches teams that escalation stalls work without solving anything.
- **Registers first on the agenda.** Every governance review opens with escalated issues and trigger-breaching risks. The meeting does not move on until each item receives either a concrete decision or a time-boxed deferral with a named executive owner.

---

## Case in practice: the late software or firmware component

Few events test register discipline faster than a critical software or firmware component slipping behind plan.

Once a component is visibly behind schedule, it is an **issue**, not a risk. Reporting *"the telemetry stack is two weeks late"* gives governance nothing useful to act on except applying unhelpful pressure. Entering it properly on the issues register forces four diagnostic questions into the open:

- **Why did it slip?** Ambiguous interface requirements imply sibling components may carry the same flaw; an unverified external dependency requires commercial escalation; an optimistic initial sizing suggests checking peer workstreams; chronic context-switching points to a capacity allocation fault.
- **What specific actions restore flow?** Re-scoping non-essential diagnostics, pairing a specialist on a bottleneck, or clearing a rig queue - never blindly throwing extra people at a late module.
- **What decision does leadership owe today?** Approving scope staging, shielding the team from competing requests, or notifying downstream integration teams.
- **How does the live plan move today?** Updating downstream integration dates immediately so dependent teams adjust against truth rather than discovering the slip on handover day.

---

## Assurance and regulated environments

In sectors governed by formal quality and functional safety standards - including ISO 9001, IEC 61508, IEC 62304, ISO 26262, and BS EN 50126 / 50716 / 50129 - auditors require traceable evidence of hazard and risk identification, mitigation, verification, and closure.

A live decision-oriented register satisfies regulatory assurance far better than retrospective compliance binders. Because every entry carries a bounded description, rationale, estimate link, owner, dated action plan, trigger window, and recorded review outcome, the audit trail emerges naturally as a by-product of genuine risk management. Compliance follows function; it never substitutes for it.
