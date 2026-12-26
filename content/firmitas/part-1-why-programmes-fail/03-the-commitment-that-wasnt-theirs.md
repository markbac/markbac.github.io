---
title: "Chapter 3: The Commitment That Wasn't Theirs"
---

# Chapter 3: The Commitment That Wasn't Theirs

A friend promises that you will drive their cousin to the airport by nine. They have not asked you. They do not know that your car is at the garage, or that the main road is closed. By the time you hear about it, the cousin has booked the flight.

Whose promise is it now? You did not make it. But if the cousin misses the plane, everyone will ask what went wrong with your driving.

Many engineering programmes begin like this. The date may come from a contract, agreed before engineering was consulted. It may come from a board announcement, or from a sales conversation that hardened into an obligation. However it arrives, the effect is the same. The people who made the commitment will not have to keep it. The people who must keep it had no part in making it.

It is one of the most common structural causes of programme failure, and it has nothing to do with skill. This chapter looks at what such a promise does to the plan, and what you can do when one lands on your desk.

---

## The plan that runs backwards

A normal plan starts with the work and ends with a date. When the date comes first, planning runs backwards. The task becomes finding a set of activities that ends on the right day.

You can recognise a backwards plan by its shape:

- **Every task is at its best case.** There is little or no contingency.
- **The risks are listed but not planned for.** The register names them, and the schedule assumes that they will not happen.
- **Tasks overlap because the date needs them to**, not because the work allows it.
- **Integration and testing get whatever time is left.**

Most of the people who build a plan like this know that it will not work. Few say so clearly, because that means challenging the date, and nobody is rewarded for starting that conversation. So the plan is presented, approved and begun.

Some months later it meets the work. Integration was given three weeks and needs eight. A supplier's part needs more checking than anyone allowed for. Each difference is reported as a delay, and each delay is treated as the team's failure to follow an achievable plan. More pressure and more reporting follow.

None of that touches the cause. The plan was built to show a date, not to describe the work.

---

## Something has to give

Time, cost and quality are tied together. Going faster usually costs more, or leaves something out. Spending less usually takes longer. Demand both, and quality pays.

Few people argue with this in general. Many programmes still behave as if they were exempt. The date, the budget and the scope all stay fixed, and nobody wants to say that something has to give.

Something gives anyway. It is usually quality, because quality is the one that can slip without showing on a dashboard. Features quietly shrink. Testing gets shorter while the acceptance criteria stay the same. Shortcuts pile up, and nobody writes them down.

This is rarely dishonesty. It is what sensible people do when all three limits are declared fixed and there is no agreed way to trade one against another. If leaders do not choose what gives, the choice is still made. It is made late, in private, by whoever is under the most pressure.

---

## A gesture is not a commitment

Dates are not the enemy. Customers have plans of their own. Bids need a price and a schedule, and boards need something to steer by. The trouble starts when two different things share one name.

| | A commercial gesture | A delivery commitment |
| :--- | :--- | :--- |
| **Where the date comes from** | What the customer, the market or the business case needs | An assessment by the people who will do the work |
| **What it tells you** | When somebody would like it | When it can probably be done, and on what conditions |
| **If the honest estimate disagrees** | The estimate is doing its job. There is a gap to manage | Something was misunderstood. Find out what |

[[CAPTION:Table]] Two kinds of date that look the same on a plan.

Many contract dates are commercial gestures. That is acceptable, as long as everyone knows it. The harm comes from writing the gesture into the plan as if it were a commitment, and then treating the honest estimate as the problem.

---

## Two ways to meet the gap

Sooner or later, somebody who understands the work produces an estimate, and it does not match the date. What happens next decides most of what follows.

```mermaid
flowchart TD
    A["The date does not match<br>the honest estimate"] --> D{"What do we<br>do about it?"}
    D -->|"Usual"| E["Squeeze the estimate<br>until it fits"]
    E --> F["Start on a plan<br>nobody believes"]
    F --> H["Find out late,<br>when little can change"]
    D -->|"Rare"| L["Say the gap out loud"]
    L --> M["Trade scope, time or cost<br>while there is a choice"]
    M --> N["Start on a plan<br>people can keep"]
    style A fill:#FAEEDA,stroke:#BA7517,color:#412402
    style D fill:#FFF4CC,stroke:#B38F00,color:#4D3B00
    style E fill:#FCEBEB,stroke:#E24B4A,color:#501313
    style F fill:#FCEBEB,stroke:#E24B4A,color:#501313
    style H fill:#FCEBEB,stroke:#E24B4A,color:#501313
    style L fill:#E1F5EE,stroke:#0F6E56,color:#04342C
    style M fill:#E1F5EE,stroke:#0F6E56,color:#04342C
    style N fill:#E1F5EE,stroke:#0F6E56,color:#04342C
```
[[CAPTION:Figure]] The gap between the date and the estimate is there either way. The choice is when to face it.

The usual route feels easier because the hard conversation is put off. It is not avoided. It comes back months later, when the money is spent and the options have gone.

The rare route needs someone with enough authority to say: *"The honest estimate does not match the date. What are we going to do about it?"* The answer may be a smaller first release, more people on one part, a later date, or a deliberate decision to accept the risk. Any of these is better than pretending.

> A plan that needs its risks to be hidden is not a plan. It is an incident report waiting for a date.

---

## If the promise lands on you

The hardest place to stand is not the sales team's or the board's. It belongs to the senior engineer or programme manager who receives the date, sees at once that it will not work, and has to decide what to do.

There are three choices:

1. **Refuse the date.** This is sometimes right. It needs good evidence, and an organisation that hears a challenge as honesty and not as obstruction. Many do not.
2. **Accept it and say nothing.** This buys a quiet month and a much harder year.
3. **Accept it as a target, and put the conditions in writing.** Work towards the date. State the gap, the risks that make it up, and the day by which each one needs a decision.

The third is the one that Firmitas is built to support. You do not have to win an argument about the date. You have to make its conditions visible, and keep them visible, so that nobody can be surprised later. It might sound like this:

> *"We will work towards the March date. Today our honest range runs from January to November, and July is the most likely. Three things decide where we land. The first is the interface, and we need an answer from the customer by the 14th. If we do not have one by then, I will come back with what it does to the date."*

This only works if someone reads the conditions and acts on them. Chapter 9 sets out the full protocol, and Chapter 10 describes a risk register that asks for decisions. Chapter 4 explains why, in many organisations, neither happens by itself.

---

## The bill nobody sees

When you deliver to a customer, a late project has a visible price: penalties, an awkward relationship, a lost renewal.

When an organisation builds something for its own use, it pays twice. It pays for the overrun. Then it pays again for every week that people spend on workarounds, old systems and manual lists because the new one is not there. If the new one finally arrives with corners cut, the organisation must live with those too.

The second bill is easy to miss, because it sits in somebody else's budget. The project's cost is in one account, the cost of waiting is in another, and the cost of the shortcuts appears years later in a third. Nobody adds them up, and nobody traces them back to the day the date was fixed.

So when you weigh up a date, ask who pays if it is wrong, including the people who are not in the room.

---

A bad promise explains how a programme gets into trouble. It does not explain why the trouble continues once somebody has pointed it out. That is the subject of Chapter 4.
