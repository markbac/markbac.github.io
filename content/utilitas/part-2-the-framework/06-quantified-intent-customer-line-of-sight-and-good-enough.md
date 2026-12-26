---
title: 'Chapter 6: Quantified Intent, Customer Line of Sight, and "Good Enough"'
---

# Chapter 6: Quantified Intent, Customer Line of Sight, and "Good Enough"

Two questions sit upstream of every engineering schedule, architecture diagram, and budget:

1. **Whose operational problem are we actually solving, and how will we measure whether life got better in the field?**
2. **At what exact threshold does further engineering improvement cost more than it is worth to that user and the business?**

Leave the first question vague, and teams build specifications that pass lab verification while failing real operators (Chapter 2). Leave the second question unanswered, and conscientious engineers polish commodity internals long after commercial value has peaked (Chapter 3). This chapter establishes the governance mechanics that answer both questions before design locks in.

---

## Establishing direct customer line of sight without scope chaos

Commercial managers often resist putting working engineers in front of end customers because they picture an unscripted conversation in which a helpful developer promises three uncosted features over coffee. That risk is easy to prevent without locking engineers inside an office.

Direct customer line of sight is an **observational discipline**, not an informal sales channel. Three rules keep it clean and high-signal:

1. **Observe the operational environment, not a conference room.** Talking to a customer's procurement lead in a carpeted meeting room repeats the mediation trap. At least two practitioners who will design and verify the system - for example, a lead systems/firmware engineer and a hardware or workflow lead - must watch real installation, operation, fault recovery, and maintenance where the work happens: the depot road, the roadside cabinet, the hospital ward, or the network operations desk.
2. **Separate problem discovery from commercial commitment.** Before any site visit or user session, brief both the team and the customer explicitly: engineers are present to understand physical constraints, workflows, and failure modes, never to agree contract variations on the spot. Every insight feeds back into structured trade-off evaluation.
3. **Include day-two maintainers alongside day-one operators.** Always interview or shadow the technician who installs, calibrates, diagnoses, and swaps faulty units, plus the support desk handling alarms. Their friction drives eighty percent of post-launch warranty and operational cost.

Even two days of structured field observation prior to Phase 1 specification routinely eliminates months of misdirected engineering and exposes environmental constraints - gloves, condensation, RF shielding, cable routing, time-per-installation limits - that never appear in tender documents.

---

## Quantifying intent with four-point outcome bands

Vague adjectives are the enemies of engineering economics. Statements such as *"fast commissioning"*, *"long battery life"*, *"low false-alarm rate"*, or *"high ingestion scalability"* mean completely different numbers to sales, engineering, and the customer.

Take a clinic that wants "shorter waits at reception". Patients now wait twelve minutes. Beyond five, some give up and miss their slot. At two, nobody complains. Below one, nobody notices. Those four numbers say more than any adjective, and the last one tells you when to stop.

Drawing on Tom Gilb's quantified specification discipline and extending it with an explicit economic ceiling, Utilitas expresses every primary value driver across **four numeric anchors**:

1. **Current Baseline:** Measurable performance in the customer's existing operation today (or competitor benchmark).
2. **Minimum Acceptable Floor (`Must-Meet`):** Below this number, the product fails operationally, violates regulation, or loses commercial viability.
3. **Target Outcome (`Commercial Goal`):** The sweet-spot performance level where the customer captures full operational value and the business wins sustainably.
4. **"Good Enough" Ceiling (`Zero Marginal Worth Above`):** The threshold beyond which tighter latency, higher scale, or richer functionality adds engineering cost, unit BOM, or schedule delay **without** generating commensurate customer willingness-to-pay or lifecycle savings.

[[CAPTION:Figure]] The outcome band for commissioning one wagon sensor. Time falls from left to right.
```threshold
span: Fails in use | Misses the 90-second shunting window | red | 60
pin: Floor: 90 s | red
span: Acceptable | Works, but slows the crew | amber | 45
pin: Target: 45 s | green
span: Worth paying for | Full operational value | green | 15
pin: Ceiling: 30 s | grey
span: Stop polishing | Faster saves no crew time | grey | 30
```

| Value Attribute | Current Baseline | Minimum Floor (`Must-Meet`) | Target (`Goal`) | "Good Enough" Ceiling (`Stop Polishing`) |
| :--- | :--- | :--- | :--- | :--- |
| **Depot node commissioning time** (gloved, wet conditions) | Manual wired rig: `18 mins` | `<= 90 seconds` per wagon (the window before shunting, Chapter 1) | `45 seconds` (NFC tap + auto-verify LED) | `< 30 seconds` (shunting crew walks for 40s between wagons anyway) |
| **Unattended battery service life** (UK route duty cycle) | `14 months` on legacy trial | `>= 60 months` (matches 5-year bogie overhaul) | `72 months` (20% margin over overhaul) | `> 84 months` (the battery is changed at the 60-month overhaul anyway, and two spare years cover a late one) |
| **False critical alarm rate** per `1,000` wagon-days | `14.0` (muted by ops desk) | `<= 0.5` | `<= 0.1` | `< 0.02` (sensor replacement cost exceeds inspection cost below this) |
| **Cloud fleet ingestion capacity** | `5,000` nodes | `40,000` nodes | `100,000` nodes | `> 150,000` nodes (the whole addressable fleet, Chapter 1) |

[[CAPTION:Table]] Quantifying operational intent from unacceptable floor to economic "good enough" ceiling.

Look at how that single four-column table transforms both blind spots from Chapter 3 at once:

- **It protects operational usefulness** by making a six-step `4-minute` touchscreen ritual fail the `<= 90 second` gloved depot floor on day one, and by tying battery life directly to the operator's `60-month` mechanical bogie overhaul cycle.
- **It stops engineering perfectionism cold** by proving visibly that building a ten-million-node custom time-series database or ten-year exotic battery pack buys **zero** extra operational value once the `150,000`-node and `84-month` ceilings are cleared.

---

## Defining "good enough" without excusing shoddy craft

In careless hands, the phrase *"good enough"* gets abused by pressured managers as cover for skipping tests, merging unreadable code, or shipping fragile hardware. Utilitas rejects that distortion completely.

A solution qualifies as **pragmatically good enough** only when three conditions hold simultaneously:

1. **Operational fitness:** It clears the Minimum Acceptable Floor and meets the Target band under real day-one and day-two environmental conditions.
2. **Systemic quality and safety:** Verification, fault containment, security, and regulatory obligations are satisfied without hidden defect debt.
3. **Maintainability by others:** Interfaces and implementation are clean and intelligible enough that the next engineer can diagnose and modify the system safely (the core discipline of *Venustas*).

Once those three conditions hold, **stopping is an act of professional discipline.** Every week saved by refusing to gold-plate past the "good enough" ceiling stays available for customer problems that genuinely need solving - or ships the product three months earlier while market value is highest.

Chapter 7 shows how to turn this quantified intent into testable value hypotheses and close contractual ambiguity gaps before engineering spend accelerates.
