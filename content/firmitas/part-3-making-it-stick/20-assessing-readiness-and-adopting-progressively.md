---
title: "Chapter 20: Assessing Readiness and Adopting Progressively"
---

# Chapter 20: Assessing Readiness and Adopting Progressively

Firmitas cannot be installed across an organisation by executive memo. Sustainable delivery discipline grows progressively - starting where leadership willingness and local capability exist, proving its worth through calmer predictability, and expanding as trust compounds.

This chapter provides two practical instruments: the twenty-six-question **Firmitas Delivery Diagnostic** (with a standalone scorecard in Appendix C) and a **four-stage progressive adoption model** designed to prevent layering new ceremonies atop unchanged dysfunctions.

---

## Assessing readiness across the six systems

Before launching changes, assess candidly how your current environment behaves across Chapter 4's six interacting systems:

1. **Human readiness:** Is surfacing an inconvenient risk or schedule gap safe, or does candour attract blame? Without basic safety, registers fill with sanitised prose.
2. **Organisational readiness:** Does operational knowledge have a seat where commitments and priorities are set, or does plan inertia override current evidence?
3. **Socio-technical readiness:** Can registers, ADRs, ICDs, and traceability links live cleanly in engineering version control, or are teams trapped in disconnected compliance portals?
4. **Delivery readiness:** Can disciplines integrate progressively across early hardware and software slices, or are builds locked into monolithic end-stage handoffs?
5. **Architectural readiness:** Are subsystem seams and inherited technical debt understood well enough to bound team ownership, or does hidden coupling force everyone to coordinate everything?
6. **Economic readiness:** Can commercial sponsors hold factual trade-off conversations around conditional estimates, or does the business model reward unvalidated promises?

Four red flags warn that broad rollout will stall unless addressed first: **fear-driven reporting**, **individual output quotas**, **tool-led transformation theatre**, and **100 percent utilisation mandates** that leave zero slack to establish foundations. Where those conditions dominate enterprise-wide, insulate a single pilot programme rather than attempting broad adoption.

---

## The Firmitas Delivery Diagnostic

Easy self-assessments flatter everyone and fix nothing. Every question below demands verifiable proof.

**Scoring rule:** Score `Q1–Q25` as follows (`Q26` is an unscored calibration check):

- **`2` (Yes - Systemic):** You can produce the concrete evidence within five minutes, and the practice holds under schedule pressure.
- **`1` (Partial - Heroic):** You can produce evidence within five minutes, but the practice covers only some teams or depends on one or two strong leads.
- **`0` (No - Absent):** You cannot produce the evidence within five minutes. If you hesitate, score `0`.

**Not applicable (`N/A`):** Five questions ask about an event that a healthy programme may not have had: `Q3`, `Q5`, `Q16`, `Q24`, and `Q25`. Mark one `N/A` only if no such event has occurred in the past twenty-four months. For `Q25`, use however many challenged estimates you have; mark `N/A` only if there are none. An event that happened but left no evidence scores `0`, never `N/A`.

**Total:** Add the points, multiply by 25, and divide by the number of questions scored, rounding to the nearest whole number. With no `N/A` answers this is simply the sum. The result is always out of `50`, the same scale as *Utilitas* and *Venustas*.

---

### Dimension 1 - Commitments and planning

**Q1.** Was your current delivery date set jointly with the people accountable for building and verifying it?
*Evidence check:* Name who set the date and who owns delivery. If they differ, produce the comparison between the team's conditional three-point estimate and the signed date, plus the recorded decision on the gap.

**Q2.** Does your live plan include a worst-case estimate tied to the specific named risks that would cause it?
*Evidence check:* Point to the worst-case figure, the named risk IDs pricing it, and each risk's single owner and trigger date today.

**Q3.** When an engineering estimate last diverged materially from a commercial target, were both numbers preserved visibly in programme records?
*Evidence check:* Open the programme record now. If the engineering baseline was overwritten by the target date, score `0`.

**Q4.** Has a phase gate in your organisation ever paused, descoped, or stopped a programme because readiness evidence fell short?
*Evidence check:* Name the programme, gate, and decision. If every historical gate passed on schedule, score `0`.

**Q5.** When schedule or budget pressure was last applied, was the risk register formally updated to record the added risk?
*Evidence check:* Produce the compression decision alongside the matching risk register entry.

---

### Dimension 2 - Requirements and specifications

**Q6.** Can you trace a mid-level requirement upward to its operational/contractual source and downward to its verification test case?
*Evidence check:* Pick a non-trivial requirement you did not author and complete both traces within five minutes.

**Q7.** Are high-risk requirements specific enough that two engineers could not build materially incompatible implementations that both satisfy the text?
*Evidence check:* Test your three highest-risk requirements against that standard right now.

**Q8.** Are baselined specifications substantially free of catch-all escape words (*appropriate, adequate, suitable, as required, as necessary, etc.*, or `to-be-determined` markers)?
*Evidence check:* Run a text search across your specification; more than five occurrences per hundred requirements scores `0`.

**Q9.** Was every baselined requirement agreed by both the stakeholder owning the need and the engineering lead owning implementation?
*Evidence check:* Sample three requirements at random and verify both names.

**Q10.** Does every requirement carry an explicit, deterministic pass/fail verification condition?
*Evidence check:* Sample three requirements and state pass/fail bounds without interpretation or *"it depends"*.

**Q11.** When a requirement changes, can you assess full impact across interfaces, derived constraints, tests, and estimates within one working day?
*Evidence check:* Check the actual turnaround and any missed downstream impacts on your last significant change.

---

### Dimension 3 - Architecture, knowledge, and capability

**Q12.** Can an engineer who joined within the last three months find the written rationale for your three most consequential architectural decisions without asking a colleague?
*Evidence check:* Test this directly against your ADR repository in under ten minutes.

**Q13.** Do you hold a current assessment of technical and domain capability gaps logged against programme milestones?
*Evidence check:* Open the assessment and point to at least one resourcing, pairing, or schedule decision it changed.

**Q14.** Does every deliberate technical debt entry carry bounded scope, a priced carrying cost, a scheduled repayment trigger, and joint sign-off?
*Evidence check:* Check your Technical Debt Register and verify all four conditions on every open entry.

**Q15.** If your three longest-serving engineers left tomorrow, are system constraints, ICDs, and design rationale preserved well enough to prevent archaeological stalls?
*Evidence check:* List what tacit critical knowledge remains undocumented today.

**Q16.** When your programme last lacked a critical-path skill, was the intervention matched honestly to criticality and runway rather than dumped onto unsupported on-the-job learning?
*Evidence check:* Name the gap, the chosen intervention, protected slack/support provided, and the outcome.

---

### Dimension 4 - Delivery flow and operations

**Q17.** Were operations, manufacturing, or field-support leads active in Phase 1 reviews early enough to shape day-two requirements?
*Evidence check:* Name the Phase 1 review they attended and one baselined diagnostic or deployment requirement they originated.

**Q18.** Could operations diagnose and recover your three likeliest field incidents today using living runbooks and telemetry without waking the build team?
*Evidence check:* Walk those three scenarios with your operations lead now.

**Q19.** Do engineers have direct sight of real operational use rather than relying purely on commercial intermediaries?
*Evidence check:* Name the most recent direct operational observation or joint walkthrough and one design trade-off it informed.

**Q20.** Are deadline-driven workarounds logged immediately in the Technical Debt Register with an expiry trigger?
*Evidence check:* Locate your last three schedule workarounds in the register.

---

### Dimension 5 - Leadership and governance

**Q21.** Can engineers state without hesitation which decisions they own outright, which require peer ARB consultation, and which escalate to the board?
*Evidence check:* Ask three engineers separately; conflicting answers or *"it depends"* scores `0`.

**Q22.** Has your governance forum materially improved or altered a major programme decision in the past quarter rather than merely recording sign-off?
*Evidence check:* Name the specific decision and how governance changed its course.

**Q23.** Does your senior programme board spend the majority of its time deciding escalated issues and trigger-breaching risks rather than reviewing task status?
*Evidence check:* Check the minutes and agenda timings of your last board review.

**Q24.** Following your last major programme miss, did accountability land on the governance decisions that set the constraints rather than solely on execution teams?
*Evidence check:* Compare the root commitment/governance decision-maker against who absorbed the post-mortem blame.

**Q25.** Over your last challenged estimates (up to three), did engineering's original most-likely figure prove closer to actual delivery duration than management's compressed target?
*Evidence check:* Compare original conditional estimates, compressed targets, and actual completion dates.

---

### Dimension 6 - Reality calibration

**Q26 (unscored).** If you wrote down your twenty-five answers above and shared them anonymously with the engineers building the product, would they agree?
*Calibration check:* Hesitation or expected disagreement is the single sharpest finding of this diagnostic - revealing the perception gap between governance narrative and bench reality.

---

## Interpreting scores and clusters

- **44–50:** Strong structural health; use the remaining gaps for targeted continuous improvement.
- **34–43:** Capable foundation carrying active, localised structural risks in one or two dimensions.
- **24–33:** Reporting looks calmer than operational reality; address Dimensions 1 and 2 urgently before downstream rework compounds.
- **14–23:** Delivery currently relies on personal heroics rather than sustainable systems; burnout and surprise slips are likely.
- **0–13:** Classic Chapter 1 conditions across most systems; intervene on one bounded pilot programme first.

```segments
title: Firmitas diagnostic score, out of 50
14 | 0 to 13 | Chapter 1 conditions. Stage 1 | red
10 | 14 to 23 | Heroics. Stage 1 | #993C1D
10 | 24 to 33 | Calmer than reality. Stage 2 | amber
10 | 34 to 43 | Capable, local risks. Stage 3 | blue
7 | 44 to 50 | Strong. Stage 4 | green
```
[[CAPTION:Figure]] The five score bands and the adoption stage each one points to.

Pay close attention to **where low scores cluster**:

- **Dimensions 1 + 2 together:** Unvalidated dates paired with ambiguous specifications - the primary engine of predictable programme failure.
- **Dimension 3 cluster:** High key-person fragility and unmanaged architectural/debt risk.
- **Dimension 5 + Q26 gap:** Governance theatre insulating leadership from engineering reality; start with Chapter 19's four Monday-morning shifts.

---

## Four stages of progressive adoption

Close diagnostic gaps incrementally across four stages:

1. **Stage 1 - Localised programme discipline (Scores 0–23):** One willing sponsor and programme lead establish conditional three-point estimates, trigger-dated risk/issue registers, and exception-driven board agendas on a single programme. Credibility comes from calmer execution, not org-wide mandates.
2. **Stage 2 - Cross-discipline alignment (Scores 24–33):** Explicit RBS decomposition (Chapter 11), versioned ICDs and ADRs (Chapter 13), in-team ARBs (Chapter 16), and aligned stream/subsystem boundaries (Chapter 17) connect hardware, firmware, software, and operations cleanly.
3. **Stage 3 - Portfolio and commercial integration (Scores 34–43):** Fixed-price tender guardrails, honest pre-signed date protocols, portfolio WIP limits, and lifecycle economics (Chapters 9 and 18) align executive commercial behaviour with delivery reality.
4. **Stage 4 - Enduring system stewardship (Scores 44–50):** Deliberate slack, candid post-mortems, and long-term capability stewardship are internalised into everyday organisational habit rather than treated as an external framework.

---

## The insulated pilot playbook (when leadership is not yet aligned)

When enterprise-wide red flags — fear-driven reporting, `100 percent` utilisation mandates, or tool-led transformation theatre — block broad adoption, do not campaign for an organisation-wide mandate. Carve out one **90-day insulated pilot programme** and let calmer delivery results pull expansion:

1. **Bound a single real value stream or delivery programme:** Choose one visible, upcoming 90-day release or subsystem with one willing executive sponsor and one cross-discipline team (`6` to `15` engineers). Never pick a trivial side project — proof only persuades sceptics when it survives real commercial load.
2. **Protect sub-80–85 percent allocation slack and cap pilot WIP in writing:** Agree explicitly with the sponsor before Week 1 that pilot engineers will not be raided for ad-hoc urgent tickets or parallel "top-priority" initiatives during the 90-day window. Reserve `15–20 percent` slack deliberately for spikes, cross-boundary integration, and risk retirement.
3. **Install Stage 1 load-bearing instruments and subtract legacy theatre:** Put a conditional `O / M / P` baseline, a trigger-dated risk register, an active issues register, and an exception-driven weekly decision review in Git — and **retire** duplicate RAG slides and status-readout meetings for the pilot team.
4. **Use Day-90 Stage 1 milestones as executive proof:** Present four concrete before-and-after measurements at Day 90: median governance decision latency (days vs. weeks), count of risks resolved ahead of their trigger date, estimate-to-actual variance without hidden overtime, and team agreement on `Q26`. Use that evidence to expand cleanly into Stage 2 on a second stream.

---

## Synchronising diagnostics across the Vitruvian trilogy (90-day sequence)

Each volume of the trilogy carries its own standalone 26-question diagnostic (each scored `0–50` and paired with an unscored `Q26` mirror). When an organisation scores weakly across multiple pillars at once, do not attempt all three change programmes simultaneously. Sequence your 90-day loops along the structural dependency order:

1. **Days 1–90 (Stabilise Load and Worth):** If *Firmitas* scores in the fractured or heroic range (`0–23 / 50`), run **Firmitas Stage 1** (conditional estimates, trigger-dated risks, sub-85 percent slack) alongside **Utilitas Stage 1** (`0–16 / 50`: direct engineer field visibility, weekly Cost of Delay, and a 5-point ambiguity gap audit on the next bid) on one insulated pilot.
2. **Days 91–180 (Layer Venustas Breathing Room):** Once delivery commitments hold and commercial gaps are priced honestly, layer **Venustas Stage 1** (`0–16 / 50`: `3-hour` daily no-meeting maker blocks, Git hotspot forensics, and extracting the `#1` high-churn hotspot behind a host-compilable seam) while advancing *Firmitas* and *Utilitas* into Stage 2.
3. **Days 181+ (Compound all three pillars):** Advance *Firmitas* (`Stages 3–4`), *Utilitas* (`Stages 3–4`), and *Venustas* (`Stages 2–4`) together so governance honesty, lifecycle economics, and architectural craft compound into one operating habit (*Venustas*, Chapter 20).

```mermaid
gantt
    dateFormat YYYY-MM-DD
    axisFormat Day %-j
    tickInterval 3month
    section Firmitas
    Stage 1 :f1, 2025-01-01, 90d
    Stage 2 :f2, after f1, 90d
    Stages 3 and 4 :f3, after f2, 90d
    section Utilitas
    Stage 1 :u1, 2025-01-01, 90d
    Stage 2 :u2, after u1, 90d
    Stages 3 and 4 :u3, after u2, 90d
    section Venustas
    Stage 1 :v1, after f1, 90d
    Stages 2 to 4 :v2, after v1, 90d
```
[[CAPTION:Figure]] The 90-day sequence across the trilogy. The last loop continues for as long as it is needed.

---

## Subtracting conflicting habits

The surest way to ruin adoption is **layering** Firmitas artefacts on top of unchanged command-and-control habits - asking teams to write conditional three-point estimates while still enforcing reverse-engineered contract dates, or introducing ADRs while keeping a slow external gatekeeping committee in place.

Whenever you introduce a Firmitas discipline, **retire the legacy report or ceremony it replaces**. Measure progress never by how many templates exist, but by whether week-three risks generate week-three decisions.
