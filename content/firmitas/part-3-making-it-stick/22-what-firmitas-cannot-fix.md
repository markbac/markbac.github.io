---
title: "Chapter 22: What Firmitas Cannot Fix"
---

# Chapter 22: What Firmitas Cannot Fix

A framework that claims universal applicability is selling ideology, not engineering. When every disappointment is blamed on "doing the framework wrong", practitioners lose the ability to tell when they are holding the wrong instrument for the job.

This chapter states plainly where Firmitas does not fit, which organisational and commercial realities defeat it even when applied in good faith, and where delivery governance hands off to the wider disciplines of product value and technical craft.

---

## Contexts where full Firmitas is the wrong instrument

### Early-stage startups without multi-discipline or regulatory coupling

A team of six software engineers exploring product-market fit with daily production deploys, zero hardware lead times, and no safety or regulatory obligations does **not** need the full Firmitas framework layer.

Formal four-level Requirement Breakdown Structures, Phase Gate records, and structured risk trigger tables cost more in friction at that scale than the errors they prevent. As Appendix D sets out cleanly, **the twelve philosophy principles apply at every scale** - honest estimates, clear ownership, direct sight of users, sustainable pace - while the formal governance instruments earn their keep only once multi-discipline coupling, physical build lead times, team scale, or regulatory consequence make informal coordination hazardous.

### Organisations where political incentives reward the dysfunction

Firmitas helps willing leaders build honest delivery systems; it cannot manufacture willingness where entrenched power benefits from opacity.

Where commercial executives are rewarded on signed booking value regardless of delivery margin, where middle-management layers justify headcount by centralising routine approvals, or where boards punish anyone bringing an early amber signal, installing Firmitas artefacts merely produces cargo-cult theatre (Chapter 21). Until executive incentives align with real delivery outcomes - or an insulated pilot proves a better alternative - systemic adoption will stall.

### Rigid procurement traps that require a hard no-bid

Some external tenders combine three lethal terms: vague catch-all requirements, refusal to contract a paid discovery phase or explicit assumption schedule, and punitive fixed-price liquidated damages tied to an arbitrary calendar date.

No internal governance framework can turn an undeliverable contract into a healthy programme after signature. As [*Utilitas* Chapter 13](../../utilitas/part-2-the-framework/13-commercial-structures-and-surviving-rigid-procurement.md) sets out, when commercial terms prohibit honest risk pricing and assumption boundaries upfront, **walking away (`no-bid`) is the only sound engineering governance decision available**.

### Irreducible domain capability deficits on compressed timelines

Risk registers and clean interfaces cannot conjure deep specialist competence out of thin air. If a programme commits to delivering a SIL 2 or DAL B certified subsystem in nine months with a team that has never worked under functional safety assurance and refuses external specialist bridging, clear governance will surface the impending failure early - which is valuable - yet it cannot make the team pass certification on schedule.

### Strictly compartmentalised environments

In classified defence or security programmes where need-to-know rules legally prohibit sharing end-user operational context or architectural rationale across subsystem teams, Firmitas's open context and living-ADR assumptions do not hold cleanly. Practitioners in compartmentalised settings must adapt local ownership and risk triggers while logging every restricted interface explicitly as an integration risk held by the cleared systems authority.

```mermaid
flowchart LR
    A{"Several disciplines, long lead times<br>or regulated evidence?"} -->|No| P["Use the twelve principles<br>Skip the formal instruments"]
    A -->|Yes| B{"Will the client allow discovery<br>or an assumption schedule?"}
    B -->|"No, with punitive damages"| N["No-bid"]
    B -->|Yes| C{"Do incentives reward<br>honest delivery?"}
    C -->|No| I["Insulated pilot first"]
    C -->|Yes| D{"Critical skills<br>available in time?"}
    D -->|No| S["Bring in specialists<br>or change the commitment"]
    D -->|Yes| F["Full Firmitas"]

    style P fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style N fill:#FCEBEB,stroke:#A32D2D,color:#791F1F
    style I fill:#FAEEDA,stroke:#854F0B,color:#633806
    style S fill:#FAEEDA,stroke:#854F0B,color:#633806
    style F fill:#E1F5EE,stroke:#0F6E56,color:#085041
```
[[CAPTION:Figure]] Is full Firmitas the right instrument? Four checks before you start.

---

## When it works, and still costs you

The cases above are about the wrong place to use Firmitas. There is a harder kind. Sometimes you use it in the right place, use it properly, and still come off worse.

Both examples below are invented, to show the pattern.

**The honest date that lost the work.** Two firms bid to refit a chain of dental surgeries. The first asks the people who will do the work, and offers 34 weeks. The second promises 26 weeks, because that is what the client hoped to hear. The second firm wins. It finishes in 31 weeks, apologises, and the client is content.

The first firm did everything that this book asks. It lost the job, and nothing that happened later proved it right.

**The small job that was managed like a large one.** Four people have ten weeks to build a booking page for a charity's summer events. They spend three weeks on a full set of requirements, a risk register and a review board. The page is excellent, and it opens after half the events have been and gone. A list on a wall would have been enough.

```compare
| The honest date | The small job
What it cost | A contract | Three weeks out of ten
Was Firmitas used properly? | Yes | Yes, but far too much of it
Could you have seen it coming? | Partly: the client wanted a date | Yes: four people and ten weeks
What to do differently | Offer a choice, then accept the risk | Keep the principles, drop the paperwork
```
[[CAPTION:Figure]] Two ways to use the framework and lose by it.

The second case is avoidable. Match the effort to the size of the job, and ask of every document who will read it.

The first is not always avoidable. You can improve your chances. Offer the client a choice, such as "26 weeks for the first eight surgeries, and 34 for all twelve". Explain what the 34 weeks protects them from. Ask how they will compare the two offers. After all that, you may still lose to somebody who says what the client wants to hear.

So be clear about what you are buying. An honest date does not win every bid. Across many jobs, it keeps you out of the ones that would have hurt you, and it makes your word worth something. That is a good trade over ten years. In any one month, it can feel like a bad one, and it is fair to say so.

---

## Conditions that limit Firmitas even in receptive organisations

- **Mid-flight rescues on broken baselines:** Adopting Firmitas at month six of an already reverse-engineered, debt-laden programme stops further self-deception and bounds remaining risk, yet it cannot recover months lost before Gate 1 existed.
- **Big-bang "transformation" rollouts:** Mandating every template across twenty programmes on Monday morning overwhelms coaching capacity and guarantees compliance theatre. Grow adoption progressively (Chapter 20).
- **Substituting checklists for engineering judgement:** Approving Gate 2 because boxes are ticked without scrutinising whether bench tests actually stressed failure boundaries turns a decision support framework into an excuse to stop thinking.

---

## The self-referential trap

Any book arguing against methodology-first thinking faces an inescapable irony: someone will hand this book to a programme office and say *"install Firmitas by Q3"*.

Philosophy layers take thought and courage; templates can be copied in an afternoon. Whenever conversations drift from *"what barrier did this week's review clear?"* toward *"does this ADR match the mandatory section headings?"*, the framework has decayed into a methodology. Only vigilant leadership pulling focus back to outcomes and decisions keeps it honest.

---

## Where Firmitas ends - and where *Utilitas* and *Venustas* begin

Even at its best, Firmitas solves **one third** of the engineering leadership problem: **structural solidity** - ensuring commitments are honest, risks generate timely decisions, quality is built into the system, and complex multi-discipline programmes stand up reliably under real-world load.

Two adjacent failure classes sit deliberately outside delivery governance alone:

- **Building the wrong thing reliably (*Utilitas*):** A programme can run exemplary Structured Foundations, retire every technical risk on time, pass validation cleanly, and still fail commercially because the portfolio funded a product customers do not value, priced its unit economics unsustainably, or ignored lifecycle operability. Those questions of value alignment, portfolio economics, and market fitness belong to the companion volume ***Utilitas***.
- **Sustaining technical elegance and mastery (*Venustas*):** Governance guardrails and in-team ARBs create the space for sound design, yet they do not teach an engineer how to partition an embedded state machine cleanly, design low-friction developer platforms, or cultivate deep cross-discipline craftsmanship that remains a joy to maintain ten years later. Those questions of structural economy, architectural beauty, and enduring craft belong to ***Venustas***.

Firmitas stands complete on its own for anyone governing engineering delivery. Recognising its boundaries simply ensures you never ask programme governance to fix a broken business model or substitute for deep engineering craft.
