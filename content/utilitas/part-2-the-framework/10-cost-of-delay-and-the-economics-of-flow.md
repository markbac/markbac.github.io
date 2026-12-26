---
title: "Chapter 10: Cost of Delay and the Economics of Flow"
---

# Chapter 10: Cost of Delay and the Economics of Flow

An ice-cream van breaks down in July. The garage can fit a second-hand part on Friday for £150, or a new one tomorrow for £400. The owner takes the new one without a second thought. Each lost day costs her £300.

In January she would wait for Friday, and be right to.

She can answer in seconds because she knows one number: **what a day is worth**. Most organisations do not know theirs. Ask five people what it would cost if a project finished a week late, and you will get five answers, from "nothing" to "everything".

Without that number, people make two opposite mistakes, often on the same day.

- An office takes three weeks to collect three quotes, and saves £600. The product that is waiting would have earned £30,000 a week. The saving cost £90,000.
- A manager asks a team to work all weekend on something that could easily have waited until March.

The number is called the **cost of delay**. It is what you lose for each week that something arrives late.

---

## Lateness comes in four shapes

You do not need to be exact. Knowing whether a week costs £3,000, £30,000 or £300,000 will settle most arguments. Start by asking which shape your delay has.

![Four Cost-of-Delay Urgency Shapes](../images/cod-urgency-profiles.png)

[[CAPTION:Figure]] Four shapes of delay, and how the remaining value falls in each one.

Each shape has its own way of working out the number.

| Shape | Everyday example | How to work out a week |
| :--- | :--- | :--- |
| **Steady** | Solar panels that save £40 a month | What it would earn or save in a week. Each week late is simply lost |
| **A closing window** | A new café, when a rival opens first | The share of customers that you will never win back, spread over the weeks |
| **A fixed date** | Costumes for a play | Almost nothing before the date, and almost everything after it |
| **A leak** | A dripping roof | What the damage costs each week until you fix it |

[[CAPTION:Table]] Four shapes of delay, and how to put a price on each.

Two of them catch people out. With a closing window, the weekly loss can be far larger than a week's sales, because the customers do not come back. With a fixed date, being early buys you very little, so spend the money on being *sure*.

---

## Small arguments become small sums

Write the number at the top of the page. Suppose that it is £30,000 a week. Now look at the decisions that usually need three meetings.

| The question | The sum | The answer |
| :--- | :--- | :--- |
| Pay £5,500 to get parts two weeks sooner? | Saves £60,000 | Yes, today |
| Buy a second test machine for £20,000, to clear a queue of four weeks? | Saves £120,000 | Yes |
| Add a feature that takes three weeks and costs £24,000, for one customer worth £45,000? | Costs £114,000 in all | Not now. Offer it in the next version |
| Pay £5,000 to speed up a part that has six weeks to spare? | Saves nothing | No |

[[CAPTION:Table]] Four decisions, at £30,000 a week.

The last one matters. Going faster is only worth paying for on the part that everything else is waiting for. Speed anywhere else just makes a longer queue.

---

## What to do first

You have three jobs and one team. Which one goes first?

Most people pick the biggest. Others pick the quickest, to get it out of the way. Neither is quite right. A better rule comes from Donald Reinertsen: **divide what a week of delay costs by the number of weeks the job will take, and start with the highest answer**. It is known as **CD3**, for "cost of delay divided by duration".

$$\text{CD3} = \frac{\text{Cost of one week's delay}}{\text{Weeks the job will take}}$$

You do this already in a hospital waiting room or at a supermarket till. Someone with one urgent, quick thing goes ahead of someone with a large, slow one, and overall everyone loses less.

Here are three jobs that need the same four people.

| Job | Weeks it takes | Cost of a week's delay | CD3 score | Order |
| :--------------------------------------------- | :----------: | :-----------------: | :-----------: | :-------: |
| **A.** Fix a fault that customers have now | 2 | £32,000 | 16,000 | 1st |
| **B.** Build a new product | 12 | £48,000 | 4,000 | 2nd |
| **C.** Move to a better internal tool | 4 | £4,000 | 1,000 | 3rd |

[[CAPTION:Table]] The biggest job is not the one to start with.

Job B is worth the most each week. But job A would have to wait twelve weeks for it, and B only has to wait two for A.

```chart type=bar title="Total cost of delay by order, £k" unit="k" colours=blue
A, B, C (highest score first) | 808
B, C, A (biggest first) | 1216
All three at once | 1274
```
[[CAPTION:Figure]] The same three jobs and the same four people. Only the order changes.

Look at the bottom bar. Doing all three at once is the most expensive choice, and it feels the busiest. The sum assumes that people lose a fifth of their time to switching between jobs. Every customer waits longer, because nothing gets finished.

The full sums, for anyone who wants to check them:

- **A, B, C:** (2 × £32k) + (14 × £48k) + (18 × £4k) = £808k.
- **B, C, A:** (12 × £48k) + (16 × £4k) + (18 × £32k) = £1,216k.
- **All at once:** A finishes in week 7.5, C in week 12.5 and B in week 20.5. That makes £240k + £50k + £984k = £1,274k.

---

## Use it with some care

The cost of delay is a guess, so treat it as one.

- **Agree it together.** If finance, sales and the team all had a hand in it, they will all use it.
- **Do not use it to hurry people.** It tells you what a queue costs. It does not tell you that people are slow.
- **Let some things jump the queue.** Safety, the law and a promise you have made do not need a score.
- **Work it out again when something changes.** A rival's launch or a new law can change the shape overnight.

---

## An engineering example

This example is invented.

A company makes chargers for electric bikes. A new model is due in the spring, and the team thinks that each week of delay costs about £25,000.

The boards need an official safety test. The usual laboratory has a slot in seven weeks. Another can start in two, for £9,000 more. The purchasing team turns it down, because the rule is to use the cheaper laboratory.

The project lead writes one line: "Five weeks at £25,000 is £125,000. The faster test costs £9,000." It is approved that afternoon.

The next month, someone offers to rush the printed manual for £2,000. The manual is ready three weeks before anyone needs it. The answer is no, and that takes one line as well.

---

## Try it on your own work

1. What does one week's delay cost on your most important piece of work? Ask three people, and compare.
2. Which of the four shapes does it have?
3. What is waiting right now for an approval worth less than the wait?
4. Score your next three jobs. Does the order surprise you?
5. What are you hurrying that nobody is waiting for?

Chapter 11 turns to another choice with a price: whether to make something yourself.
