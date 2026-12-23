---
title: "Chapter 11: Reuse, Rework, Buy, Build: Architecture as an Economic Instrument"
---

# Chapter 11: Reuse, Rework, Buy, Build: Architecture as an Economic Instrument

Few architectural choices waste more money than getting the build-versus-reuse decision backwards.

Left entirely to engineering instinct, teams regularly succumb to *Not Invented Here*: writing bespoke message queues, custom OTA bootloaders, or home-grown analytics frameworks because existing components look imperfect on paper. Left entirely to executive instinct, organisations succumb to the opposite pathology - *Forced Legacy Shoehorning*: ordering teams to reuse an internal platform or cheap third-party module on the unexamined assumption that reuse is automatically faster and cheaper.

Chapter 1's FreightSense-M4 suffered both failures simultaneously: shoehorning a stationary cellular daemon onto moving freight wagons (`£2.2m` battery warranty loss) while custom-building a time-series database (`14 engineer-months` wasted).

Utilitas governs every subsystem acquisition choice through a strict, ordered four-step hierarchy - **Reuse -> Rework -> Buy -> Build your own** - gated at every step by **verified fitness for purpose** and **full lifecycle Total Cost of Ownership (TCO)**.

---

## The ordered four-step hierarchy

Whenever a product requires a subsystem, component, or service, evaluate the four options in strict sequence from lowest wheel-reinvention risk to highest custom investment:

```mermaid
flowchart LR
    G0["Subsystem Need &<br>Testable Envelope<br>(Functional + NFRs)"] --> S1{"1. REUSE as-is?<br>Fits envelope &<br>lifecycle TCO?"}
    S1 -->|Yes| D1["Adopt behind<br>clean seam"]
    S1 -->|No| S2{"2. REWORK cleanly?<br>Modest adaptation<br>without shoehorning?"}
    S2 -->|Yes| D2["Refactor / extend<br>with bounded NRE"]
    S2 -->|No| S3{"3. BUY / OSS?<br>Proven external<br>fit & viable TCO?"}
    S3 -->|Yes| D3["Procure / integrate<br>behind adapter"]
    S3 -->|No| D4["4. BUILD bespoke<br>(Differentiating IP<br>or unique physics)"]

    style D1 fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style D2 fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style D3 fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style D4 fill:#EEEDFE,stroke:#534AB7,color:#3C3489
```

1. **Reuse (as-is):** Use an existing, verified internal component, hardware block, or standard platform service unchanged. When it genuinely fits the operational and non-functional envelope, nothing beats zero new defects, zero NRE, and existing operational familiarity.
2. **Rework (targeted adaptation):** Modify or extend an existing asset *provided its core architecture aligns with the new constraints* - for instance, adding a new sensor channel to a proven data-acquisition board whose power budget, RTOS scheduling model, and safety partitioning already fit.
3. **Buy (commercial off-the-shelf or mature open source):** Procure a proven commercial module, SaaS service, or well-maintained permissive open-source library (`e.g. Zephyr RTOS, mbedTLS, PostgreSQL`) for undifferentiated capability where external ecosystems amortise R&D across thousands of users.
4. **Build (bespoke in-house engineering):** Design and build from scratch **only** when steps 1 to 3 fail fitness-for-purpose or lifecycle TCO, *or* when the subsystem embodies core competitive differentiation and proprietary physics/algorithms your business exists to own.

---

## The non-negotiable gate: fitness for purpose vs shoehorning

The hierarchy above works **only** if Step 1 and Step 2 enforce a ruthless technical gate: **never shoehorn an asset that violates physical, operational, or architectural invariants just because someone assumes reuse saves money.**

Forced shoehorning is one of the most expensive illusions in engineering management. You can recognise a shoehorn trap by four early warning signs:

- **Inverted non-functional assumptions:** Reusing mains-powered daemon code on a primary lithium cell, enterprise cloud libraries on `256 KB` RAM, or benign-office enclosures in corrosive trackside environments.
- **Adapter NRE exceeding clean implementation:** Writing three brittle translation layers, polling wrappers, and timing workarounds costing `£140,000` to preserve a "free" legacy module that would have cost `£95,000` to replace cleanly.
- **Safety or regulatory contamination:** Dragging `80,000` lines of unverified legacy C into a `BS EN 50128 SIL 2` or `IEC 62304 Class C` partition where retrospective static analysis and structural test coverage cost five times more than writing a compact `6,000`-line clean module.
- **Coupled roadmap gridlock:** Tying a nimble new product's release cadence to a monolithic legacy platform owned by an overloaded team with twelve months of competing commitments.

If a one-week Phase 1 technical spike reveals any of those four conditions, **Reuse/Rework fails the fitness gate immediately**, and evaluation moves cleanly to **Buy** or **Build**.

---

## Weighing the four economic dimensions on one canvas

For options that *do* clear technical fitness-for-purpose, choose between them across four explicit economic tests (template in Appendix C):

| Evaluation Dimension | Key Questions to Price in Ranges (`£`) |
| :--- | :--- |
| **1. Full 5-to-10-Year TCO** | What is total discounted cost across upfront integration NRE, per-unit royalty/BOM, factory provisioning impact, annual support/SaaS escalation, and security/compliance upkeep across `P10 / P50 / P90` fleet volume? |
| **2. In-House Skill & Bus-Factor Reality** | Do we genuinely employ engineers with deep, current competence to build *and* sustain this domain (`e.g. LTE-M modem firmware, cryptographic stacks, switching PSU EMC`) for ten years - or are we betting the company on one contractor? |
| **3. Strategic Product Horizon** | Is this undifferentiated commodity plumbing (where *Buy/Reuse* frees scarce talent) or core differentiating capability across our next three product generations (where *Build* compounds competitive advantage and avoids vendor margin capture)? |
| **4. Modularity & Switching Option Value** | If a commercial vendor triples licence fees in Year 3, gets acquired, or end-of-lifes a chip, does a narrow interface adapter let us swap the component for `£40k`, or does vendor lock-in force a `£1.5m` system rewrite? |

[[CAPTION:Table]] The four economic filters governing Reuse, Rework, Buy, and Build decisions.

---

## Protecting option value with narrow architectural seams

Architecture carries direct financial **option value**: the right, without the obligation, to swap an underlying technology later at bounded cost when economics or supply chains shift.

Suppose at `5,000` Year-1 units **Buying** a pre-certified third-party cellular/GNSS module (`£16` BOM) beats **Building** a discrete RF design (`£8` BOM, `£220k` NRE), whereas at `100,000` Year-3 units **Building** saves `£800,000` in unit BOM (`£580,000` net after the `£220k` NRE).

If firmware scatters vendor-specific `AT` modem commands across forty application files, switching at Year 3 costs `£350,000` of painful firmware surgery and regression risk - wiping out half the gain. If Phase 1 isolates the modem behind a clean `200`-line transport interface (`Venustas` deep-module craft), the company captures **both** halves of the economic curve: fast, low-NRE market entry via **Buy** in Year 1, followed by a cheap `£35,000` swap to high-margin hardware in Year 3 once volume is proven!

Good architecture turns irreversible bets into affordable options. Chapter 12 shows how to price uncertainty directly when deciding how much to spend on early discovery before committing.
