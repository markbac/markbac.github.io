---
title: "Appendix E: End-to-End Worked Example"
---

# Appendix E: End-to-End Worked Example

Chapter 1 left SignalCore in trouble. It was a successful product, and it had become so tangled that a change which once took five weeks now needed thirty. This is the story of how the team put it right in eighteen months, while still selling it.

The product is invented, and the numbers have been chosen to be realistic. SignalCore is a box that watches the motors that move railway points. You need to know no more than that.

---

## Where it started

There were 45,000 boxes in use, for five railway operators. Three more were asking for quotations.

Inside, the software was full of exceptions. There were twenty-nine: most were special requests from customers, and the rest were there for older circuit boards. They produced twenty-two versions of the software to look after. Only two people, Claire and Tomas, understood how it all fitted together. Tomas had just handed in his notice.

Somebody suggested what somebody always suggests: stop for a year and rewrite it from the beginning.

The new director and Claire said no. A year without new work would lose all three new customers. Half the team would still be looking after the old versions. And a rewrite would quietly lose everything that the old software knew and nobody had written down.

They chose to repair it in place, one piece at a time, while it kept working.

```timeline
Month 0 | Stuck | 22 versions, 30 weeks for a change | red
Months 1-3 | Make room | Time to think, and a safety net | amber
Months 4-9 | Mend the joins | One version, and a new customer | blue
Months 10-18 | Keep it that way | Habits, not heroes | green
```
[[CAPTION:Figure]] Eighteen months, with no stop in deliveries.

---

## Months 1 to 3: make room, then find the trouble

**First, time.** Nobody can untangle anything in the gaps between meetings. Fourteen regular meetings were cancelled, and four mornings a week were kept free of them.

**Next, memory.** Tomas had four weeks left. The obvious use of them was to fix as many faults as he could. Instead, he explained to Claire and three colleagues *why* things were as they were, and they wrote it down: five short decisions and one clear picture.

**Then, evidence.** The team did not ask which code was ugliest. It looked back over a year of changes and asked where the trouble really was. Out of 184 files, **four** were behind most of the changes and about four in five of the faults that had reached customers.

Another 140 files were old and unlovely, and nobody had needed to touch them for eighteen months. The team left them alone. It is hard to walk past ugly work that is doing no harm, but time spent there would have helped nobody.

**Last, a safety net.** Before changing anything, the team recorded what the software did now, for every customer, right or wrong. That gave them 164 quick checks that ran in under two seconds on an ordinary laptop. If a change altered something by accident, they knew at once.

With that in place they could start. Most of the exceptions were not really different software. They were different *numbers*, such as when to turn on a heater. Nineteen of the twenty-nine moved into a small settings file for each customer.

> **What to take from it:** make time, save what people know, look at the evidence, and build a safety net. Only then change something.

---

## Months 4 to 9: mend the joins

The remaining ten exceptions were there because the circuit board had changed over the years, and the software had to guess which one it was running on.

So the electronics, mechanical, software and online teams did something they had not done before. They sat down together *before* the next board was designed, and agreed what each needed from the others:

- The board now **says which version it is**, so the software does not have to guess.
- The new sensor's plug **fits only one way**, because it is fitted at night by people in wet gloves.
- The box **marks a doubtful reading as doubtful**. Before, the online system tried to work that out for itself and sometimes got it wrong.
- When a box fails, it **leaves a note** of what it was doing.

The last exceptions went. Twenty-two versions became one.

### Two bad days

It did not all go smoothly.

**Month 5: it did not fit.** The single version was too big for the memory in some of the older boxes. The easy answer was to split the software in two again, which is how the trouble had begun. The team looked for waste instead. It found enough old diagnostic messages that nobody read, removed them, and had room to spare.

**Month 6: a strange delay.** One of the quick checks failed. The old software waited for a fraction of a second after a certain heater came on, and nobody knew why. It turned out that one customer's motors depended on it. A rewrite would have dropped the delay, and somebody would have found out from a railway line that had stopped working. The team turned it into a setting, with a name and a reason.

Then came the test that mattered. A new customer wanted a change of the kind that had been quoted at thirty weeks. It took **nine and a half**, and it won an order for 18,000 boxes.

> **What to take from it:** the safety net earned its cost on the day it caught something that nobody knew.

---

## Months 10 to 18: keep it that way

A big tidy-up feels like the end. It is not, because the habits that made the mess are still there. The team changed three of them:

- **The rules.** The ninety-page manual that nobody read was retired. A computer now checks the simple rules while people work. The few that need judgement fit on six pages, each with its reason.
- **The testing.** One of the two laboratory rigs now runs by itself every night, and does the unkind things that the real world does: cold, broken wires and failing power.
- **The people.** Claire withdrew her request to leave. She taught two others to lead design decisions with her, and the job of writing those decisions down went round six people.

---

## What changed

| | At the start | After 18 months |
| :--- | :--- | :--- |
| **Versions of the software** | 22 | 1 |
| **Time to make a major change for a customer** | 30 weeks | 5.5 weeks |
| **Time to find out whether a change broke something** | Hours, waiting for a rig | Seconds, on a laptop |
| **Returned boxes with no fault found** | 38% | 6% |
| **People who understand it well enough to lead** | 2 | 6 |
| **Uninterrupted time for each engineer, every week** | Under 4 hours | Over 15 hours |

[[CAPTION:Table]] The same product, eighteen months apart.

The last two rows made the others possible. The software improved because people had time to think, and it will stay improved because more than two of them understand it.

---

## Try it on your own work

1. If one person left next month, what would nobody else understand? Could they start explaining it this week?
2. Which few parts cause most of your trouble? Have you counted, or are you guessing?
3. Which ugly but harmless thing could you leave alone?
4. Before your next big change, how would you know that you had broken something?
5. Which of your "special versions" are really the same thing with different settings?

Checklists for these steps are in [Appendix C](c-venustas-instruments-and-checklists.md).
