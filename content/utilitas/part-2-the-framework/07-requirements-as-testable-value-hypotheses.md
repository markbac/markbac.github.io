---
title: "Chapter 7: Requirements as Testable Value Hypotheses"
---

# Chapter 7: Requirements as Testable Value Hypotheses

In delivery governance (*Firmitas*, Chapter 11), requirements are decomposed into a Requirement Breakdown Structure (RBS) so every clause is atomic, unambiguous, traceable, and verifiable. That discipline guarantees that engineering builds what the specification says.

Utilitas governs the step immediately upstream: **making sure what the specification says actually creates the value the customer and business expect, with zero unpriced ambiguity sitting between them.**

Most requirements documents fail economically because they record **premature solutions** masquerading as needs, and leave silent **assumption gaps** across commercial and operational boundaries. Treating requirements as **testable value hypotheses** corrects both flaws before heavy implementation spend begins.

---

## Separating the value hypothesis from the assumed solution

Stakeholders almost never ask for an outcome; they ask for the first technical mechanism they imagined on the train home.

- *"We need a real-time 5G video feed on every remote substation gate."*
- *"Add a local touch-panel display onto the wayside telemetry enclosure."*
- *"Build an AI anomaly-detection pipeline across all raw motor-current waveforms."*

Accepting those requests straight into a specification locks the highest-cost implementation path before anyone checks whether it solves the underlying economic problem. Reframing a solution request into a **testable value hypothesis** uses a simple four-part structure:

```markdown
1. Operational Problem: [Who suffers what measurable loss or hazard today, and how often?]
2. Value Hypothesis:    [Delivering capability X under field constraint Y will shift outcome Z
                         from Baseline B to Target T, saving/generating £V per year.]
3. Cheapest Falsifier:  [What 1-to-2 week spike, field log check, or mock workflow could prove
                         this hypothesis wrong before full build?]
4. Solution Envelope:   [Candidate technical approaches ranked from simplest to most complex.]
```

Apply that lens to *"Add a local touch-panel display onto the wayside enclosure"* (`+£19.50` BOM per unit, extra IP67 gasket cutout, condensation failure risk, `£1.95m` across `100,000` units):

- **Operational problem:** Installation technicians cannot tell during commissioning whether sensor wiring polarity, cellular signal strength, and cloud registration succeeded before climbing down the gantry.
- **Value hypothesis:** Giving technicians unmistakable pass/fault confirmation within `30 seconds` of power-up reduces repeat gantry climbs and installation errors from `18%` to `< 1%`, saving `£42` per install.
- **Candidate solutions compared:** A `£19.50` sunlit LCD touch-panel versus three high-brightness bicolour status LEDs behind a sealed light-pipe (`£0.28` BOM) paired with an NFC tap diagnostic page on the technician's existing ruggedised phone.

Testing the LED + NFC mock-up with four technicians in twenty minutes proves it beats the LCD in sleet, eliminates a sealing failure mode, and saves `£1.92m` in fleet BOM. Locking the LCD into Clause 3.4 on day one would have destroyed nearly two million pounds while passing every traditional traceability audit.

---

## Closing the asymmetric ambiguity gap before commitment

Chapter 2 identified the **asymmetric ambiguity gap**: wherever a high-level requirement leaves room for interpretation, the customer silently fills the gap toward *more functionality*, the supplier's business case silently fills it toward *minimum cost and time*, and both sides ignore *day-two operations*.

You close that gap not by writing five-hundred-page legalistic novels, but by running a mandatory **Boundary & Operational Gap Audit** across five explicit dimensions before signing a bid or passing Gate 1:

1. **System boundary and external integration ownership:** Where data crosses into a customer ERP, SCADA, or maintenance system, who owns schema mapping, deduplication, retry buffering, authentication lifecycle, and rate-limiting? Write down both **In Scope** and **Explicitly Excluded** behaviours side by side.
2. **Physical and environmental operating envelope:** Temperature extremes, thermal solar load, vibration spectrum, ingress protection, chemical washdown, glove/PPE constraints, and power-brownout profile.
3. **Connectivity and degraded-mode economics:** Who pays for SIM provisioning and excess data retries? What happens locally when backhaul drops for seventy-two hours, and how much edge buffer is priced?
4. **Day-two commissioning, diagnostics, and RMA workflow:** How is a unit installed in ninety seconds, how does first-line support distinguish hardware failure from network or configuration error remotely, and how is a unit replaced in the field without losing asset history?
5. **Lifecycle maintenance, security updates, and end-of-life:** How many years of security patches, certificate rotations, cellular generation changes, and spare-parts availability are included in the headline price versus billed under annual support?

```mermaid
flowchart LR
    RAW["High-Level Clause<br>'Integrate alerts & support<br>remote fleet updates'"] --> AUDIT["5-Point Boundary &<br>Day-2 Gap Audit"]
    AUDIT --> IN["Priced In-Scope Baseline<br>(Testable bounds + NRE/TCO)"]
    AUDIT --> EX["Explicit Exclusions &<br>Priced Option Menu"]
    IN --> ALIGN["Symmetric Shared Contract<br>(Zero hidden expectation gap)"]
    EX --> ALIGN

    style RAW fill:#FCEBEB,stroke:#A32D2D,color:#791F1F
    style AUDIT fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style ALIGN fill:#E1F5EE,stroke:#0F6E56,color:#085041
```
[[CAPTION:Figure]] From a vague clause to a contract that both sides read in the same way.

Notice the commercial power of turning exclusions into a **priced option menu** rather than a blunt refusal. Telling a customer *"SAP work-order translation is out of scope"* breeds friction. Saying *"Base price £X includes signed JSON webhook delivery with 72-hour edge buffering; full SAP Plant Maintenance work-order adapter with shunting suppression is available as Option B for +£85k NRE and +6 weeks"* forces the asymmetric gap into broad daylight while the customer still owns the budget trade-off.

---

## Prioritising requirements by economic leverage, not stakeholder volume

In traditional backlog workshops, every stakeholder labels eighty percent of their wish list *"Must Have"*. Treating "Must Have" as an uncosted badge guarantees bloated scope.

Under Utilitas, every candidate capability group is paired with two rough ranges before entering the baseline:

- **Incremental Value Range (`£` revenue enabled, operational cost saved, or regulatory/safety loss avoided).**
- **Incremental Lifecycle Cost Range (`£` NRE + unit BOM impact x volume + ongoing support/op-ex + schedule delay cost).**

Capabilities fall cleanly into four quadrants:

1. **High worth, modest lifecycle cost:** Baseline core - build first and protect.
2. **High worth, high lifecycle cost:** Run a targeted Chapter 7 spike to find a simpler mechanism (like the LED + NFC solution) or price explicitly with the customer.
3. **Low worth, low cost:** Defer behind the "good enough" line until core flow is proven.
4. **Low worth, high lifecycle cost:** Kill immediately, regardless of how loudly an internal proxy champions it.

To price those trade-offs confidently without relying on guesswork, engineers and leaders need fluency in cash flows, time value of money, and range-based proposals - the subject of Chapter 8.
