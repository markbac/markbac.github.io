---
title: "Appendix E: End-to-End Worked Example"
---

# Appendix E: End-to-End Worked Example

Chapter 1 told the story of a programme that failed. This is the story of a similar one that went well. It had surprises too. The difference is what people did when they met one.

The programme is invented, and the numbers have been chosen to be realistic. You do not need to know anything about railways to follow it.

---

## The job

A railway wants boxes beside its track that listen to passing trains and warn when a wheel bearing is wearing out. Each box, called TrackWatch-R2, must run on a small solar panel all winter and send its warnings by mobile phone network.

A team of twenty-four people in two cities will build it: electronics, software and the safety alarm in Manchester, and analysis and online systems in Krakow.

The railway asks for the first boxes in **36 weeks**, at a fixed price.

---

## Before signing: two weeks of finding out

The request asked for two things. The box must send everything it hears, all the time. It must also run all winter on the small solar panel. Each sounds reasonable. Nobody had checked whether both could be true.

In Chapter 1, sales would have signed, and engineering would have found out later. This time the company spent £18,000 on two weeks of tests before it answered. The result was clear. Sending everything would use about nine times more power than the panel could supply in December.

So the company went back with a different offer:

- **Change the design.** The box works out for itself whether a bearing sounds worn. It sends a short summary every fifteen minutes, and the full recording only when something is wrong.
- **Agree the date in two steps.** The railway pays for six weeks of groundwork. At the end of that, the company gives a date that it can stand behind.

The railway had wanted a date that day. It accepted, because nobody else had noticed the problem with the power.

> **What to take from it:** the cheapest time to find an impossible requirement is before anybody has promised to meet it.

---

## Weeks 1 to 6: groundwork

The team used the six weeks to answer three questions.

**What exactly must it do?** Each need became something that could be tested. "Runs all winter" became *"keeps working for fourteen dark days in a row at minus 25 degrees"*. "Warns quickly" became *"the alarm arrives within two and a half seconds, even if the rest of the box has crashed"*.

**What is the most important design decision?** The team split the box in two. A small, simple part raises the alarm, and nothing else can stop it. A larger part does the clever analysis. Only the small part needs the strictest safety checks, so the analysis can keep improving without repeating them. The team wrote the decision down on one page, with the reasons.

**How long will it take?** The people doing the work gave three figures: 38 weeks if everything goes well, 44 most likely, and 54 if the named risks all happen.

```threshold
span: Not credible | Faster than the best case | grey | 4
pin: Best: 38 | green
span: Possible | If nothing goes wrong | amber | 6
pin: Likely: 44 | blue
span: Reserve | Held by the sponsor | green | 6
pin: Promise: 50 | green
span: Named risks | What they cost if all happen | red | 4
pin: Worst: 54 | grey
span: Not priced | Re-estimate | grey | 3
```
[[CAPTION:Figure]] The estimate and the promise, in weeks. The railway first asked for 36.

The company planned for week 44 and promised week 50. The six weeks between them were a reserve, and only the sponsor could release it. The railway was also told, in writing, what could push the date towards week 54.

The three biggest risks went on one page. Each had an owner, and a day by which somebody had to act.

| Risk | How likely, and why | What it would cost | What we will do | Act by |
| :--- | :--- | :--- | :--- | :--- |
| The vibration sensors arrive late | Medium. The supplier has been late once in the last three orders | 5 weeks | Order now. Leave room on the board for a second type | Week 10 |
| The solar charger causes radio interference and fails its test | Medium. It is a new circuit, and this is a common fault | 6 weeks | Book an early test, long before the official one | Week 16 |
| The railway's test computer is not ready | High. It depends on another project that is already late | 4 weeks | Build a stand-in, and put the dependency in the contract | Week 8 |

[[CAPTION:Table]] The three biggest risks at week six, all owned by a named person.

> **What to take from it:** a promise needs a reserve, and a risk needs a date.

---

## Weeks 7 to 34: building, with three surprises

The two cities worked at their own pace and joined their work together every few weeks. Nobody was booked for more than four days in five, so there was room to deal with trouble when it came.

It came three times.

**Week 8: the railway's test computer was late.** This was the risk marked "high". The stand-in was ready, so nobody sat idle. The company wrote to the railway the same day, calmly, and said what it meant for the date.

**Week 16: the charger failed its early test.** It was causing radio interference, as the team had feared. The fix went into the next version of the circuit board, which was already planned for week 25. The delay was nothing, and the cost was about £6,000. Without the early test, the fault would have appeared in the official one at around week 38, with every board already made.

**Week 27: a connector arrived three weeks late.** Nobody had predicted this one. The sponsor released two weeks of the reserve. The railway agreed to receive one minor feature, a screen for replaying recordings, a month after the rest. Nobody was asked to work weekends, and no test was skipped.

> **What to take from it:** good planning did not prevent the surprises. It meant that there was something to meet them with.

---

## Weeks 35 to 46: proving it

The team had kept its test results and design decisions in order as it went along. Preparing the safety evidence took four days. On programmes that leave this until the end, it can take months.

The official tests passed first time. The independent safety assessor asked for two small clarifications.

The first boxes were installed in **week 46**. That was two weeks later than the most likely estimate, and four weeks earlier than the promise.

Two weeks after that, the team held a review, even though the programme had gone well. It compared the first estimate with what had happened. The connector had taken three weeks longer than expected, so the checklist for the next product now asks about connectors early.

---

## The same moments, twice

| Moment | Chapter 1 | This programme |
| :--- | :--- | :--- |
| **Before signing** | Nobody asked engineering | Two weeks of tests found the impossible part |
| **The honest estimate** | Arrived in week three and was set aside | Became the plan |
| **The biggest risks** | Noted, with mitigation plans | Each had an owner and a date to act by |
| **A supplier or customer is late** | Found out when it was needed | A stand-in was ready |
| **A design fault** | Found after the parts were built | Found in an early test, fixed in the next version |
| **The delay** | Eight months, announced at month six | Two weeks, taken from the reserve |
| **The review** | New templates | One change to a checklist, for a known reason |

[[CAPTION:Table]] Two similar programmes. Neither team was cleverer than the other.

---

## Try it on your own work

1. Which two of your requirements has nobody checked against each other?
2. Do you have three figures, or one? Who has seen all three?
3. How much reserve is there, and who may release it?
4. Which risk will be expensive if nobody acts this month?
5. What could you test early that is now planned for the end?

Blank versions of the estimate, the risk register and the one-page decision record are in [Appendix C](c-firmitas-instruments-and-templates.md).
