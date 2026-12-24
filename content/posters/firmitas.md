---
title: Firmitas
subtitle: "Will it hold? Building delivery systems that stay solid under load"
byline: Mark Bacon. Book I of the Vitruvian Engineering Trilogy
colours: {header: "#0C447C", primary: "#185FA5", strong: "#0C447C", secondary: "#185FA5", accent: "#BA7517", highlight: "#D6E8FA", subtitle: "#D6E8FA", accent-text: "#0C447C"}
footer:
  centre: "Trilogy: **Firmitas** (does it hold?), Utilitas (is it worth it?), Venustas (can we still change it?)"
  right: "© 2025–2026 Mark Bacon, CC BY-NC-ND 4.0"
  qr: https://markbac.github.io/firmitas/
  qr-label: Read the book
---

## Why programmes fail {.abstract}

The people doing the work almost always know what is wrong. They rarely make the decisions that settle the outcome, and the people who do rarely bear the full cost. So programmes fail slowly, in plain sight, and the blame travels down to the team that gave the warning. **Fix the system, not the people.**

## 1. Story: it was decided in week three {.wide}

A contract is signed for fourteen months. Nobody has asked the engineers. In week three they bring an honest estimate of seventeen months and three red risks. What the board does next decides everything.

```compare
| The board notes the risks | The board acts on the risks
Week 3 | "Send us mitigation plans. The date is unchanged." | Three risks, three decisions: call the client, fund a bench test, buy the test rig
Month 4 | Six weeks of rework, because the team had to guess | The interface is settled and the unsuitable part is already replaced
Finish | 22 months, and only the readers of status reports are surprised | 17.5 months, and the client has known since month one
Afterwards | Engineers learn that honesty is punished. The next programme fails the same way | The board trusts the next estimate, because the last one was true
```

Same engineers, same product. No miracles, only early truth turned into timely decisions. The tools below make that normal.

## 2. Deliver: three phases, three real gates {.wide}

Work moves through three phases. The first settles the problem, the interfaces, and the biggest unknowns. The second builds and integrates in short loops. The third confirms what the team already believes, so it should hold few surprises.

```flow
[Structured foundations|#0F6E56] -Gate 1-> [Iterative development core|#185FA5] -Gate 2-> [Rigorous validation|#534AB7] -Gate 3-> [In service|grey]
A gate checks evidence, not the calendar. If the evidence is short: pause and fund it, stage the scope, or stop. A gate that always says yes is theatre.
```

## 3. Estimate: ranges that narrow with evidence

Give three numbers: a best case, a most likely case, and a worst case. Attach the conditions that the best case needs and the named risks that would cause the worst. The range narrows only when spikes, prototypes, and tests replace guesses.

```uncertainty label="Estimate relative to actual"
Inception | 0.25 | 4 | 0
Early spikes | 0.5 | 2 | 1.5
Gate 1 | 0.67 | 1.5 | 3.3
Gate 2 | 0.89 | 1.12 | 7.7
Gate 3 | 1 | 1 | 10
```

A single date set at inception does not remove the uncertainty. It hides it. If a client date and the honest estimate differ, keep both visible and decide openly how to close the gap.

## 4. Flow: keep slack, or queue

Work arrives unevenly, so a fully booked team has nowhere to put a surprise. Waiting time grows gently at first, then very quickly.

```plot type=function from=0.3 to=0.95 title="Waiting time as a team fills up" xtitle="Share of capacity booked" ytitle="Wait, as a multiple of task time" height=175
curve: Wait | x / (1 - x)
rule: 0.8 |
```

The dashed line marks 80 percent: plan to about there. The rest is not idle time. It absorbs surprises, helps other teams, and pays for better tools. The curve is a simple model, but real teams bend the same way.

## 5. Risk: a decision with a deadline

A risk register is useful only if it makes someone decide. Write six things for each risk, then let the trigger date do the chasing.

```cards cols=2 style=label
What | The exact condition and its consequence
How likely | A rating with one line of evidence
How much | Weeks, cost, or capability at stake
Who | One named owner
Plan | Actions with dates
Trigger | The date it escalates automatically
```

```mermaid
flowchart LR
    A["Open risk"] --> B{"Trigger<br>date"}
    B -->|Mitigated| C["Closed"]
    B -->|Not yet| D["Board decides<br>that week"]
    D -->|New date| A
    B -->|It happened| E["Active issue"]
    E --> F["Resolved and<br>re-baselined"]

    style A fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style B fill:#FAEEDA,stroke:#854F0B,color:#633806
    style C fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style D fill:#EEEDFE,stroke:#534AB7,color:#3C3489
    style E fill:#FCEBEB,stroke:#A32D2D,color:#791F1F
    style F fill:#E1F5EE,stroke:#0F6E56,color:#085041
```

If the date arrives and the risk is still open, it goes to the board, which must act and not just take note. A risk with no trigger date is only a worry written down.

**Too vague:** "Supplier risk."

**Useful:** "The supplier's telemetry library has not been tested against our failover timing. If it fails, replacing it takes four weeks. The technical lead tests it by the end of week 6, and we review the fallback options in week 7."

## 6. Debt: four conditions, or it is just a shortcut

Shortcuts are normal. Hidden shortcuts do the damage. A deliberate shortcut is acceptable only when all four of these are true.

```cards cols=2 style=top
Bounded | Isolated behind a clean interface | #185FA5
Priced | Its daily cost is written down | #0F6E56
Scheduled | A trigger, with capacity reserved | #BA7517
Co-signed | By engineering and the business | #534AB7
```

If one is missing, the business has taken on a cost that nobody agreed to pay.

## 7. Principles: twelve in short {.wide}

```cards cols=4 style=top
1. Engineering is a systems discipline | Improving one team or one number can make the whole worse.
2. Deliver outcomes, not outputs | Closed tickets are not the goal. A working product is.
3. Commitments need consent | A date set by others is a target with someone else's name on it.
4. Knowledge lives near the work | Ask the people who build and test, and listen to the answer.
5. Leadership owns the system | If good teams keep struggling, look at how the work is set up.
6. Decisions are engineering artefacts | Record the options, the owner, and the reason.
7. Flow beats utilisation | Busy is not the same as moving. Limit work in progress.
8. Slack is the capacity to improve | Without it, every surprise becomes a delay.
9. Quality is a system property | Build it in early. You cannot test it in at the end.
10. Shortcuts have delayed costs | Someone pays later, usually someone who had no say.
11. Failure is information | Blame teaches people to hide the next risk.
12. Trust your people | Their judgement took years to build and is easy to lose.
```

## 8. Ask: five questions for Monday {.wide}

```cards cols=5 style=top
Date | Did the people doing the work help to set it?
Gates | Has one ever paused, descoped, or stopped a programme?
Requirements | Would two engineers build the same thing from each high-risk one?
Debt | Does every entry meet all four conditions?
Board | Does it spend most of its time on decisions, not status?
```

## In short {.summary}

Trust the team. Management exists to remove barriers, not to create them.

### Nobody is the villain

Leaders who set dates too early are doing what their organisation taught them. Change what it rewards.

### Not a method to install

Start with the principles. Process without them is only theatre, and the same failures arrive slightly later.

### Where it stops

It can help a willing organisation. It cannot make an unwilling one care.

