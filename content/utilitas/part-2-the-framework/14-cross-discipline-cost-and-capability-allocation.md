---
title: "Chapter 14: Spend Where It Saves: Costs That Cross Team Boundaries"
---

# Chapter 14: Spend Where It Saves: Costs That Cross Team Boundaries

A hotel's purchasing manager finds cheaper towels and saves £3,000 a year. It is a good result, and it earns a mention at the staff meeting.

In the laundry, the new towels take longer to dry. They wear thin and have to be replaced sooner. At the front desk, a few more guests complain, and a few more get something off their bill. Nobody connects these things. The laundry manager is asked to explain the electricity.

```chart type=waterfall title="The cheaper towels: yearly effect, £" unit="£" height=300
Cheaper towels | +3000
Longer drying | -4500
Replaced sooner | -2500
Refunds to guests | -1500
Net effect | =-5500
```
[[CAPTION:Figure]] The purchasing report shows only the first bar.

Everyone did their job, and the hotel is £5,500 a year worse off. When each team looks after its own costs, somebody has to look after the total.

---

## How a saving becomes a cost

It happens in the same way almost everywhere. One team has a target it can see. Its easiest way to meet the target is to pass a little work to the next team. That team does not know where the work came from, and the first team does not know that it went anywhere.

```mermaid
flowchart LR
    T["A team has<br>its own target"] --> S["It saves £1"]
    S --> W["Extra work moves<br>to the next team"]
    W --> C["The next team<br>spends £5"]
    C -->|"Nobody connects<br>the two"| T
    style S fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style W fill:#FAEEDA,stroke:#854F0B,color:#633806
    style C fill:#FCEBEB,stroke:#A32D2D,color:#791F1F
```
[[CAPTION:Figure]] A saving that costs money.

It works the other way too, and here lies the opportunity. If a pound saved in one place can cost five in another, then a pound *spent* in the right place can save five. But the team that has to spend it gets the bill, and another team gets the benefit. Unless somebody looks at both, the offer will be refused every time.

---

## Five places to look

| Spend a little more on | To save on | An everyday example |
| :--- | :--- | :--- |
| **Room to grow** | Squeezing and starting again | A school builds with space for one more classroom |
| **Sorting things out at the start** | Handling, moving and storing | Post is sorted at the front desk, not carried round every floor |
| **Making it easy to fit** | Time and mistakes on site | Furniture that clips together one way only |
| **Making it easy to check** | Slow inspections and faults that slip through | A form that shows at once what is missing |
| **A second source** | Standing still when the first one fails | A café that has an account with two bakers |

[[CAPTION:Table]] Five trades that often pay, and that no single team will suggest.

These are places to look, not answers. Room to grow is a waste if you never grow. Do the sum each time, with the quantities you really expect (Chapter 9).

---

## Bring everyone to one table

Reports will not find these trades, because each report stops at the edge of a team. People can find them in half a day, if the right people are in the room and it is early enough to change something. *Utilitas* calls this the **System Allocation Workshop**.

1. **Put the shared numbers on the wall.** Show what each one may cost, how many you expect, what a week's delay costs (Chapter 10), and what a visit or a mistake costs. People cannot make good trades with numbers they have not been shown.
2. **Follow the work from start to finish.** At every handover, ask both sides: *"What do we do to save £1 here that costs you £5?"* Then ask it the other way: *"If you had £1 more, what could you save us?"*
3. **Move the money.** If purchasing should spend more so that the laundry can spend less, change both budgets. If you leave the budgets alone, you have asked somebody to miss their target as a favour.
4. **Write down why.** Record each trade on half a page, agreed by everyone who gave or gained.

Do not skip the last step. Six months later somebody new will notice that the towels are expensive. They will find a cheaper one, and be proud of it.

---

## An engineering example

A battery-powered sensor listens to a machine and sends everything it hears over the mobile network, every five minutes. The electronics team has kept its parts as cheap as possible.

Suppose that it spent another £1.15 on memory and processing. The sensor could then work out for itself what matters, and send a short summary four times a day. It would transmit far less, so it could have a smaller battery, which saves £3.40. The mobile and data charges over five years would fall by about £16.20 in today's money.

```chart type=waterfall title="A cleverer sensor: net gain on each one, £" unit="£" height=300
Memory and processing | -1.15
Smaller battery | +3.40
Airtime and data | +16.20
Net gain | =18.45
```
[[CAPTION:Figure]] A review of the parts list sees only the first bar.

Every sensor would be £18.45 better off. Yet if you ask the electronics team how to cut costs, this idea will never come up. It makes their number worse.

---

## Where to start on Monday

1. Think of a cost that annoys your team. Trace it back to the decision that caused it, in whichever team that was.
2. Go and see them. They almost certainly do not know.
3. Ask what your own team does that costs others money, and expect a list.
4. Choose one trade that would pay. Work out who would spend and who would save, and take the sum to somebody who can move the budget.

Chapter 15 widens the view again, from one piece of work to everything you are trying to do at once.

The [interfaces and co-design guideline](../../guidelines/interfaces-and-co-design.md) works through five of these trades for a connected product.
