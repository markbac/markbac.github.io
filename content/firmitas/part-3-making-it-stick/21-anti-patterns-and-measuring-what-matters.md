---
title: "Chapter 21: Anti-Patterns and Measuring What Matters"
---

# Chapter 21: Anti-Patterns and Measuring What Matters

Two forces derail delivery governance during adoption more reliably than any technical hurdle: **compliance anti-patterns** that preserve the outward rituals of Firmitas while discarding its philosophy, and **perverse metrics** that quietly reward teams for hiding risk, inflating velocity, and overloading capacity.

They belong in the same chapter because they feed each other. What leadership measures dictates which anti-patterns become rational survival behaviour.

---

## Seven adoption anti-patterns and their corrections

Every failure mode below shares one root: skipping Chapter 6's philosophy layer and installing templates atop an unchanged authority culture. Watch for the telltale shift in governance questions from *"are our decisions and outcomes improving?"* to *"did the team fill in the template correctly?"*

| Anti-pattern | Observable warning signs | Structural correction |
| :--- | :--- | :--- |
| **1. Committed date as anchor** | Estimates challenged downward until they match contract dates; risks coloured amber to protect schedule narrative | Keep commercial target and most-likely baseline separate; log any gap as an owned red risk (Chapter 9) |
| **2. Cargo-cult registers & gates** | Risk registers grow without closures; boards spend five minutes on risks before task status; gates never pause | Put escalated issues and trigger-breaching risks first on the agenda; stay until owned decisions are recorded (Chapter 10) |
| **3. Empowerment theatre** | Autonomy language paired with closed-door architectural overrides and unconsulted priority churn | Calibrate trust explicitly through competence, context, and written decision boundaries (Chapter 8) |
| **4. Output obsession in outcome dress** | "Value streams" judged on story-point velocity or ticket count; sprint demos skip operational impact | Separate transient team flow checks from outcome success criteria; never tie rewards to velocity |
| **5. "Lightweight" as zero discipline** | Skipping ICDs, ADRs, risk triggers, and debt logs in the name of agility; verbal decisions lost within weeks | Strip ceremonial bloat while keeping minimum viable engineering records in version control (Chapters 13, 17) |
| **6. Delegating system health downward** | Running team "resilience workshops" while keeping 100% utilisation, chronic WIP churn, and ambiguous specs | Locate systemic barriers at leadership level where authority to change funding and WIP sits (Chapter 7) |
| **7. Post-mortem amnesia** | Growing lessons-learned folders while successive programmes repeat identical specification and integration misses | Audit governance and commitment decisions first in every retrospective; verify structural fixes at Gate 1 (Chapter 5) |

[[CAPTION:Table]] Seven common Firmitas adoption anti-patterns, observable symptoms, and structural corrections.

---

## Why curated burndown and velocity theatre deceive leadership

Measurement is never neutral. The moment a local tracking number becomes an executive target, rational people optimise the number at the expense of the system (Goodhart's Law).

Nowhere is this clearer than in **burndown, velocity, and green milestone theatre**:

- **Curated sprint burndowns and story-point velocity** tell senior management almost nothing about whether the integrated product works. Under scrutiny, teams split tickets smaller, defer gnarly hardware-firmware integration bugs to separate backlogs, or relax Definitions of Done so the chart slopes neatly downward while systemic risk mounts off-stage.
- **Crude defect counts and coverage quotas** penalise rigorous testing: bug counts drop when people stop logging inconvenient edge cases, and line coverage climbs through assertion-free tests that never catch field failures.
- **Individual engineer productivity rankings** (commits, pull requests, tickets closed) punish the senior engineer who spends two days clarifying an ambiguous interface or mentoring a colleague - preventing three weeks of downstream rework while looking "unproductive" on a commit graph.

```cycle
Number as target | Velocity, coverage, green milestones | navy
People game it | Split tickets, defer hard bugs | amber
Chart looks good | Leadership is reassured | green
Risk builds | Integration problems wait | red
Pressure rises | The number matters even more | #534AB7
```
[[CAPTION:Figure]] How a local measure turns into theatre once it becomes a target.

Firmitas **explicitly rejects** individual output rankings, sprint velocity as a commitment stick, resource utilisation targets above ~80 percent, and diagnostic maturity scores used as team KPIs.

---

## Measuring what actually governs flow, quality, and honesty

Instead of policing activity, Firmitas measures three distinct layers - **system health**, **estimation and governance honesty**, and **external outcomes** - focusing on signals that reveal friction early without punishing candour.

### 1. Flow, queue depth, and task-switching signals (Operational cadence: weekly / fortnightly)

- **Concurrent WIP and task-switching per engineer:** How many active projects or unrelated workstreams is each engineer forced to juggle within a single week? High context-switching is the fastest leading indicator of cognitive overload and impending schedule slip.
- **Queue depth and blocked duration:** How long work sits waiting on external clarifications, rig availability, peer reviews, or board decisions versus active engineering touch time (flow efficiency).
- **Automated integration & HIL pass stability:** Whether real cross-boundary slices build and pass deterministically on hardware benches, exposing integration drift in hours rather than months.

### 2. System health and estimation calibration (Programme cadence: monthly / phase gates)

- **Conditional estimate-to-actual delta:** Comparing actual phase durations against original three-point baselines *alongside whether stated enabling conditions held*. Over successive programmes, this reveals whether most-likely estimates are well calibrated and whether missed dates stem from sizing errors or unacted risk conditions.
- **Governance decision latency:** Elapsed days between a risk breaching its trigger window (or an issue escalating) and leadership recording a concrete, resourced decision.
- **Defect escape rate by originating phase:** Where defects were introduced (requirements, interface design, code) versus where they were caught (bench, validation, field) - directly testing Chapter 11 and Chapter 15 upstream rigour.
- **Deliberate debt balance and rework ratio:** Whether logged technical debt is retiring on schedule or compounding into rising rework percentages.
- **Formal-to-informal risk gap:** Periodically asking engineers directly what worries them most and checking whether those exact items sit visibly at the top of the formal risk register.

### 3. Operational and business outcomes (Portfolio cadence: quarterly / post-release)

- **Operational reliability and field incident rate** (especially incidents traceable to omitted day-two diagnostic or recovery requirements).
- **Total cost to operate, support, and evolve** the deployed capability relative to business case expectations.
- **Verified customer or operator adoption** solving the real-world problem the investment funded.

---

## Matching metric to cadence - and serving learning over comfort

Reviewing lagging customer adoption weekly produces knee-jerk noise; reviewing blocked integration queues quarterly misses the window to help. Keep operational flow indicators with delivery leads weekly, system-health and decision-latency metrics at monthly programme governance, and outcome metrics at portfolio checkpoints.

Above all, apply one test to every dashboard in your organisation: **does this measure exist to make senior management feel comfortable, or to expose where the system needs a leadership decision while options remain cheap?** Keep the learning instruments; delete the comfort theatre.
