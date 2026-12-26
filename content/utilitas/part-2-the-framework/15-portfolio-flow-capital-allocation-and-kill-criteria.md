---
title: "Chapter 15: Portfolio Flow, Capital Allocation, and Kill Criteria"
---

# Chapter 15: Portfolio Flow, Capital Allocation, and Kill Criteria

A cook with one oven and five dishes does not put all five in at once. Every dish would come out late, and none would come out right. The cook asks which one is needed first, and what can wait.

Even a perfectly priced product business case fails if it enters an overloaded portfolio where thirty "strategic priorities" fight over the same twelve principal hardware, firmware, and platform engineers.

Most executive teams treat portfolio management as an annual budget-allocation spreadsheet: if twenty initiatives each display a positive Net Present Value (`NPV`) and fit inside total headcount salaries, all twenty get approved onto the roadmap. Six months later, every programme is late, teams are thrashing across four concurrent projects, cross-programme dependencies are missed, and actual capital return collapses.

Utilitas governs the portfolio not as a static list of funded spreadsheets, but as a **capacity-constrained economic flow system**.

---

## The hidden tax of excess portfolio work in progress (`WIP`)

Launching more concurrent initiatives than bottleneck engineering domains can absorb without multitasking destroys portfolio return through three compounding effects:

1. **Delayed cash inflows across every project simultaneously.** Suppose two independent initiatives each require `6 months` of dedicated effort from a core embedded team and each generate `£40,000/month` in net cash flow once launched.
   - **Sequenced (`WIP = 1`):** Project 1 ships at Month 6 (earning `6 x £40k = £240k` during Months 7–12); Project 2 ships at Month 12. Year-1 cash generated: **`£240,000`**.
   - **Run concurrently (`WIP = 2` with realistic `20%` multitasking context-switching loss):** Neither ships at Month 6; *both* slip to Month 14.4. Year-1 cash generated: **`£0`**, plus extra Year-2 delay loss (`-£192,000` combined). Starting Project 2 six months "earlier" cost the business over four hundred thousand pounds and delivered **nothing** sooner.

```chart type=line title="Cumulative net cash, £k" axis="£k" colours=green,red values=last
series: One at a time, Both at once
Month 0 | 0 | 0
Month 3 | 0 | 0
Month 6 | 0 | 0
Month 9 | 120 | 0
Month 12 | 240 | 0
Month 15 | 480 | 48
Month 18 | 720 | 288
```
[[CAPTION:Figure]] The same two projects and the same team. By month 18 the gap is £432k.
2. **Unresolved cross-programme and regulatory dependencies.** When Platform Team A is split across five initiatives, its API or safety-evidence deliverable for Programme B slips silently past its trigger date, idling twenty downstream engineers.
3. **Starvation of strategic slack.** Hundred-percent portfolio loading leaves zero reserve to respond to an urgent customer opportunity, semiconductor obsolescence notice, or high-CD3 field defect without blowing up three other committed dates.

**Hard governance rule:** Cap active portfolio WIP at the throughput capacity of your **tightest bottleneck skill group** (frequently senior systems/RF/safety/verification leads, never total generic headcount), holding **15–20% unallocated capacity** for unplanned operational friction and rapid discovery spikes.

### Managing a shared multi-discipline bottleneck and CapEx/OpEx walls

In multi-product hardware-software divisions, the true constraint is almost never total software headcount — it is a tiny shared specialist pool, such as **two principal RF/EMC and functional-safety engineers serving four active product streams**. If portfolio leadership launches all four programmes simultaneously because each product team has available firmware coders, every hardware spin and safety-case review queues behind those same two specialists, stalling all four launches together. Sequence the shared specialist calendar explicitly by `CD3`, stagger Gate 1 hardware freezes so two PCB EMC pre-compliance runs never collide in the same month, and cross-train one enabling peer per stream to lift the bottleneck deliberately.

Equally, refuse to let **accounting labels (`CapEx` vs. `OpEx`)** distort whole-lifecycle cash flow. Organisations routinely approve an inflated `£400k` capitalised external platform purchase (`CapEx`, amortised over five years on the P&L) while blocking a `£60k` sustaining-engineering cleanup or internal test-rig investment (`OpEx`, hitting this quarter's operating margin). Present portfolio choices on **incremental cash flow and multi-year NPV first** (`Chapter 8`), then let finance classify the approved cash flows cleanly into statutory accounting lines afterward.

---

## Five economic questions for every portfolio review

Run monthly or quarterly portfolio governance by exception (focused on triggered risks, dependency dates, and capital reallocation, never passive status readouts) around five questions:

1. **What is the current CD3 (`Cost of Delay / Remaining Bottleneck Duration`) of active and queued bets?** Sequence bottleneck capacity so high-CD3 work finishes fast rather than starving inside multi-way splits (Chapter 10).
2. **What does starting this new initiative today actively displace or delay?** Require every "start" proposal to name explicitly which queued or active initiative gives up capacity and price that displaced Cost of Delay honestly. If executives refuse to name what pauses, they have not prioritised; they have merely wished.
3. **Are upstream foundations and cross-programme dependencies verified?** Starting full build before Phase 1 value hypotheses, boundary gaps, and regulatory review lead times (`for example, a 24-week wait for an independent safety review`) are cleared turns capital into rework. Manage cross-programme and statutory dependencies as first-class portfolio risks with explicit **trigger dates**.
4. **Could we survive this one going badly?** If its worst case would break the promises of three others, record that as a risk to the whole portfolio, with a trigger date.
5. **Has any active initiative breached its pre-agreed kill or pivot criteria?**

---

## Defeating sunk-cost inertia with pre-committed kill criteria

Stopping a failing programme mid-flight is the hardest emotional act in corporate governance. Without objective rules set *before* egos become attached, sunk spend (`"we already invested £1.1m"`) keeps zombie initiatives alive long after their forward-looking economics turned negative (Chapter 4).

Utilitas neutralises sunk-cost bias by writing **explicit Kill / Re-evaluate Triggers** on the Gate 1 investment sheet before main build starts:

- **Market / Customer Trigger:** *"If binding pilot commitments cover fewer than two of the five hospitals by Week 20, pause the build and re-evaluate."*
- **Unit TCO / Physics Trigger:** *"If Rev A hardware + factory test + 5-year connectivity TCO exceeds £54/unit at P50 volume with no viable redesign path, halt before production tooling."*
- **Remaining-Spend NPV Trigger:** Evaluate **forward incremental NPV** from today onward (`ignoring all sunk spend to date`). Whenever remaining cost to finish and support exceeds remaining discounted cash inflows - or yields a far lower return per bottleneck engineer-month than the top queued opportunity - **stopping or pivoting is a governance success, never a personal failure.**

Celebrate teams whose early Phase 1 falsifier spikes kill a weak `£1.8m` idea for `£35,000` in Week 4. Punishing honest bad news guarantees that teams hide broken economics until `£1.8m` is gone.

---

## Matching funding models: one-time projects versus persistent value streams

Finally, match how you fund engineering capacity to the economic lifecycle of the asset:

- **Use bounded project funding** for genuine one-off deliverables: a contracted customer adaptation, a factory migration, or decommissioning a legacy service with a clear completion date.
- **Use persistent product / value-stream funding** for long-lived revenue platforms and multi-generation product families. Disbanding a cross-disciplinary embedded/cloud team the day Version 1.0 ships destroys the exact domain, customer, and architectural knowledge needed to capture high-margin variants and keep operational TCO low across Years 2 to 8. Fund stable teams against multi-year customer and financial outcomes (`Chapter 16`) rather than recreating project-startup overhead every nine months.
