---
title: "Chapter 12: Decision-Making Under Uncertainty and the Value of Information"
---

# Chapter 12: Decision-Making Under Uncertainty and the Value of Information

Before you paint a whole room, you try the colour on one wall. It costs a tester pot and an afternoon. You do it because repainting the room would cost far more, and because the result might change your mind. If you had already decided to use that colour whatever it looked like, the tester would be a waste of money.

Executives and engineers argue constantly over early prototypes, field trials, and architectural spikes.

To an anxious sponsor watching the calendar, spending three weeks and `£22,000` on a small trial looks like "delaying the real work". To an unanchored research engineer, "reducing technical risk" can become an open-ended excuse to spend six months tinkering in the lab without shipping anything.

Both errors disappear once you price **decisions under uncertainty** and calculate the **Expected Value of Information (`EVI`)**. Discovery is neither procrastination nor free academic curiosity; it is an economic purchase of uncertainty reduction whose maximum sensible price can be calculated in ten minutes.

---

## Reversible versus irreversible engineering bets

Before running any calculation, classify the decision in front of you by **cost of reversal**:

- **Two-way doors (low reversal cost):** Choosing an internal logging schema behind a clean wrapper, picking between two pin-compatible microcontrollers from the same family, or trialling an alert threshold in cloud software. If wrong, you reverse the choice in days for a few thousand pounds. **Rule:** Do not stall in analysis; pick a sensible option within hours, bound it behind a clean interface, and let empirical reality teach you.
- **One-way doors (high reversal cost):** Signing a fixed-price `£4m` tender, cutting steel injection-mould tooling (`£85k` + 14 weeks), potting `20,000` non-replaceable batteries, or locking an unpartitioned safety architecture. If wrong, reversal costs hundreds of thousands of pounds and months of critical-path delay. **Rule:** Price the risk with a decision tree and buy targeted information *before* walking through the door.

---

## Expected monetary value on a napkin decision tree

Consider a concrete one-way hardware-enclosure decision on a ruggedised industrial monitoring node (`40,000` units over four years):

- **Choice A (Standard polycarbonate ultrasonic-welded housing):** Saves `£3.00` per unit (`+£120,000` gross margin over the fleet), **provided** the ultrasonic weld survives high-pressure alkaline washdown in food/chemical plants. However, mechanical engineers estimate a **`30%` chance** that thermal cycling cracks the weld in Year 2, triggering a `£950,000` field warranty replacement and reputational loss.
- **Choice B (Machined/die-cast bolted housing with fluorosilicone O-ring):** Proven immune to alkaline washdown (`~1%` residual risk = `-£10k` expected warranty), but adds `£3.00` BOM per unit and `£40,000` die-cast tooling (`-£160,000` cost vs Choice A's best case).

Compute **Expected Monetary Value (`EMV`)** relative to baseline:

$$\text{EMV}(\text{Choice A}) = (0.70 \times £0) + (0.30 \times -£950,000) = -£285,000$$

$$\text{EMV}(\text{Choice B}) = -£160,000 - £10,000 = -£170,000$$

Without further information, gambling blindly on Choice A to "save `£160,000` on BOM and tooling" carries an expected value **`£115,000` worse** than Choice B, plus catastrophic tail risk.

---

## Pricing a spike: the Expected Value of Information

Now ask the decisive Utilitas question: **what if we run a two-week accelerated thermal-shock and alkaline washdown chamber test on twenty rapid-machined/welded sample housings before ordering production tooling?**

Suppose the lab test costs `£14,000`, plus `0.5` weeks of schedule float priced at `£10k/wk CoD` = `£5,000` (**`£19,000` total spike cost**), and reliably reveals whether the weld survives:

- **In the `70%` case where the weld passes accelerated life testing** (reducing residual failure probability from `30%` down to `2%`): we confidently select **Choice A**, incurring only `0.02 x -£950k = -£19,000` residual risk instead of `-£170,000` on Choice B.
- **In the `30%` case where the weld cracks in the chamber:** we select **Choice B** (`-£170,000`) *before* shipping forty thousand defective units into customer plants.

```mermaid
flowchart LR
    D["Decision Today"] --> NO["No Spike: Pick Safer Choice B<br>Expected Cost = -£170k"]
    D --> SP["Run £19k Chamber Spike"]
    SP --> PASS["70% Pass: Pick Choice A<br>Residual Risk = -£19k"]
    SP --> FAIL["30% Fail: Pick Choice B<br>Cost = -£170k"]

    style SP fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style PASS fill:#E1F5EE,stroke:#0F6E56,color:#085041
```
[[CAPTION:Figure]] The decision with and without the test.

Calculate the expected outcome **with the spike**:

$$\text{EMV}(\text{With Spike}) = -£19,000 + (0.70 \times -£19,000) + (0.30 \times -£170,000) = -£19,000 - £13,300 - £51,000 = -£83,300$$

Compare `-£83,300` (with the `£19,000` spike) against `-£170,000` (best decision without the spike):

$$\text{Net Economic Gain from the 2-Week Spike} = £170,000 - £83,300 = \mathbf{+£86,700}$$

Spending `£19,000` on two weeks of empirical physics testing generates **`+£86,700` in net expected value** (`> 4.5x` return on investment) while capping catastrophic downside.

---

## Calibrating probabilities and accounting for imperfect tests

Two practical questions arise the first time an engineering team runs an `EVI` tree on Monday morning:

1. **Where do the probabilities (`30%` vs. `70%`) come from without guessing blindly?** Following Douglas Hubbard's calibration method, avoid asking engineers for a single intuition number off the cuff. Ask for a **90 percent confidence interval** (*"give me a low bound and a high bound such that you would take a 9-to-1 wager the real failure rate sits between them"*) and test any probability estimate with the **equivalent-bet check**: *"Would you rather bet £100 that the ultrasonic weld survives washdown, or bet £100 on drawing a green ball from a bag containing 7 green balls and 3 red balls?"* Adjusting the ratio until both bets feel equally attractive rapidly cures both overconfidence and false precision.
2. **What if the early test itself is imperfect?** Accelerated chamber tests are rarely 100 percent decisive — they carry both **false passes** (a lab specimen survives two weeks yet cracks in field chemical exposure) and **false failures** (an overly harsh fixture rejects a viable design). Always price residual risk *after* a positive test (as the `2%` residual tail above did) rather than assuming a spike buys absolute certainty. If a proposed spike still leaves `15%` to `20%` residual ambiguity on a `£1m` failure mode, its true `EVI` drops sharply — either redesign the test to mirror real field stress closer, or skip the weak test and pick the safer hardware directly.

---

## Three rules that prevent both blind gambling and endless research

Applying Value of Information across engineering governance enforces three crisp rules:

1. **Zero value in measuring variables that cannot change a decision.** If Choice B would still be chosen even if a test succeeded (for example, because regulatory rules mandate metal housings anyway), the economic value of testing Choice A is **strictly `£0`**. Cancel curiosity spikes that do not sit on a real decision fork.
2. **Cap spike spend well below the Value of Information.** Never spend `£80,000` and eight weeks studying a decision whose maximum swing between options is `£50,000`. Timebox every Phase 1 spike explicitly with a clear falsifiable question.
3. **Sequence high-uncertainty, high-consequence falsifiers into Weeks 1 to 4.** As Barry Boehm's spiral economics showed, buying information on the riskiest physical, power, RF, or customer-workflow assumption first maximises option value: if the core physics fails, you pivot or kill the programme after spending three percent of budget rather than ninety percent.
