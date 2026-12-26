---
title: "Chapter 16: Field Telemetry, Honest Value Metrics, and Boardroom Fluency"
---

# Chapter 16: Field Telemetry, Honest Value Metrics, and Boardroom Fluency

A library is proud that it lent more books than last year. Then somebody asks how many were read. Nobody knows. It turns out that most of the increase came from one new rule, which lends every school pupil four books whether they want them or not.

The library was counting what it did. It was not finding out whether it helped.

When you decide to spend money on something, you are making a guess about the future. Only what happens afterwards tells you whether the guess was right. This chapter covers three things: how to find out, how to stop the numbers from misleading you, and how to explain it all to the people who hold the money.

---

## Count what happened, not what you did

It is easy to count activity, because you control it. It is harder to count results, and they are what you wanted.

| It is easy to say | It is better to know |
| :--- | :--- |
| We sent out 12,000 units | How many are switched on and working after three months |
| The alert system went live on time | How many alerts led somebody to do something |
| We made it for less than £38.50 | What each one costs in a year, with repairs and visits |
| We added 24 features | How many of them people use |
| We trained 300 staff | What those staff now do differently |

[[CAPTION:Table]] Activity on the left, results on the right.

Decide how you will find out before you begin. If you need a meter, a survey or a count, it is much easier to include at the start. Ask people's permission where you need it, and collect only what you will use.

Keep one other thing separate. How well the work is *going* and whether it is *worth doing* are different questions. *Firmitas*, Chapter 21, covers the first. A team can be calm and punctual, and still be making something that nobody wants.

---

## Every target needs a partner

A school is judged on exam results. It quietly stops entering the weaker pupils. The results go up.

Nobody was wicked. They did what the number asked. The economist Charles Goodhart noticed this pattern, and it is often put this way: **when a measure becomes a target, it stops being a good measure.**

You still need targets. The answer is to give each one a partner that would show the damage.

| If you reward only this | You may get this | So watch this as well |
| :--- | :--- | :--- |
| Low purchase price | Things that break | Cost of repairs over two years |
| Speed | Work sent out half finished | Problems found afterwards |
| Sales signed | Promises that cannot be kept | Profit a year after delivery |
| Short waiting times | People rushed through | People who have to come back |

[[CAPTION:Table]] Pair each target with a measure of the harm that it could do.

Show the two numbers side by side, on the same page, to the same people. If they go to different meetings, nobody will notice when one rises at the other's expense.

---

## Speak the language of the person with the money

Two people ask the head of a school for £8,000.

The first says that the boiler's heat exchanger is corroded, and the controls are out of date. The second says, "The boiler failed on eleven days last winter. Each time, we sent a year group home. We also spend £3,000 a year on repairs. A new one would stop both, and pay for itself in under three years."

It is the same boiler. The first person described the machine. The second described what it does to the school.

People who do technical work often lose these arguments, and then decide that nobody cares about quality. Usually nobody explained what it was costing. So put it on one page, in four steps.

```steps cols=4
What it costs now | Doing nothing is never free. Add up the waste, the delay and the risk | red
What it would take | A range, for a limited piece of work | amber
What you would get back | How much each year, and when it has paid for itself | green
How you will show it worked | One thing that anybody can check, with a date | blue
```
[[CAPTION:Figure]] A request for money, on one page.

The first step does most of the work. If you leave it out, the choice looks like "spend £90,000" against "spend nothing". That is never the real choice.

Here is an invented example. A team's old software makes every release slow and risky.

```chart type=waterfall title="The yearly cost of doing nothing, £k" unit="k" height=300
Slow releases | +252 | red
Sorting faults by hand | +135 | red
Risk of a failure | +75 | red
Every year | =462
```
[[CAPTION:Figure]] Step 1, as a picture. Doing nothing has a price.

- **What it costs now:** about £462,000 a year.
- **What it would take:** £72,000 to £117,000, for the worst fifth of the problem only.
- **What you would get back:** £260,000 to £340,000 a year. It should pay for itself in about four months.
- **How you will show it worked:** within two releases, the checks take 4 days in place of 18.

Notice the size of the request. It does not ask to rebuild everything. A limited piece of work with a clear test is much easier to say yes to, and it earns trust for the next one.

Be honest about the doubts, too. A finance director has seen a great many confident numbers. A fair range will stand out.

Appendix C has a template.

---

## Go back and look

Twice a year, take everything that was finished one or two years ago. Get out the original plan. Ask two questions.

1. Which of our guesses were wrong, and by how much?
2. What will we do differently in the next plan?

Do not look for someone to blame, or you will only be shown the good ones. You are looking for habits. Perhaps you always guess the building cost well, and always forget what it costs to look after the thing. Once you know that, your next plan is better at once.

An hour is enough. Hardly any organisation does it, so it is an easy way to get ahead.

---

## An engineering example

This example is invented.

A company sells a sensor that warns factories when a motor is wearing out. The monthly report says that 9,000 have been sold and that the alerts work. Yet few customers order a second batch.

The team adds one more number: how many alerts led to a repair. The answer is one in fourteen. Most warnings go off when a machine starts up, and the staff have learned to ignore them.

The fix is to wait for ninety seconds after the start. It costs £14,000. The team explains it to the finance director in one sentence: "Customers are ignoring us, and that is why they do not reorder."

Six months later, more than half of all alerts lead to a repair. The number of alerts has fallen by two thirds. On the old report, that would have looked like a disaster.

---

## Try it on your own work

1. What do you count every month? Is it something you did, or something that changed?
2. Which of your targets could somebody meet by doing harm? What is its partner?
3. What does your biggest nuisance cost each year if nobody touches it?
4. Explain that nuisance to someone outside your work, in two sentences.
5. Which plan from last year will you go back and check?

This is the end of Part Two. Part Three looks at the people, and at what it takes to make these habits last.
