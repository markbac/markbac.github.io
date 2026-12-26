---
title: "Chapter 9: Whole-Life Cost: What It Really Costs to Own"
---

# Chapter 9: Whole-Life Cost: What It Really Costs to Own

A small charity needs a printer. One costs £50 and its ink works out at 8p a page. Another costs £170 and uses 2p of ink a page. The treasurer, who is careful with money, buys the cheap one.

The charity prints ten thousand pages before the printer wears out. The careful choice has cost £850. The expensive one would have cost £370.

The treasurer looked at the price, because the price was on the label. The rest of the cost was real, but nobody had written it down. The true cost of anything is the price of buying it, plus the price of living with it, plus the price of getting rid of it. Accountants call this the **total cost of ownership (TCO)**. This chapter is about seeing all of it before you choose.

---

## Eight places where cost hides

Most people count the first three costs below and forget the other five. The names change from one kind of work to another, but the list hardly does. Here it is for the office coffee machine in Chapter 7.

| Cost | Ask | For an office coffee machine |
| :--- | :--- | :--- |
| **1. Designing it** | What does it take to decide and create this? | Choosing the machine |
| **2. Getting ready** | What must be in place, or approved, before we start? | Plumbing, and a safety check |
| **3. Making each one** | What does every extra one cost? | The machine itself |
| **4. Setting up each one** | What does it take to prepare it and check it? | Fitting it, and showing people how to use it |
| **5. Running it** | What does it use every day? | Beans, milk and electricity |
| **6. Helping and fixing** | What happens when it goes wrong? | Breakdowns and call-outs |
| **7. Keeping it fit for use** | What must change as the world changes? | Descaling, servicing and new parts |
| **8. Ending it** | How do we stop, and what is left behind? | Taking it away |

[[CAPTION:Table]] Eight costs that belong on every estimate.

Most people see only the first few.

```iceberg waterline="The price on the label"
above: Designing it
above: Getting ready
above: Making each one
below: Setting up each one
below: Running it
below: Helping and fixing
below: Keeping it fit for use
below: Ending it
```
[[CAPTION:Figure]] The costs below the line usually arrive in somebody else's budget, in a later year.

Put all eight on one page, even if some are guesses. A rough figure in every row is far more use than an exact figure in three. If a row really is nothing, write "nothing", so that others can see you thought about it.

Do the same for the choice of doing nothing. Carrying on as you are is rarely free.

---

## The right answer changes with the numbers

Go back to the printers. If the charity had printed only five hundred pages, the cheap printer would have been the right one: £90 against £180. Neither printer is better. It depends on how much you print.

```chart type=line title="Total cost of each printer, £" axis="£" colours=red,green values=last
series: Cheap printer, Expensive printer
0 pages | 50 | 170
2,000 pages | 210 | 210
4,000 pages | 370 | 250
6,000 pages | 530 | 290
8,000 pages | 690 | 330
10,000 pages | 850 | 370
```
[[CAPTION:Figure]] The lines cross at two thousand pages.

You can find the crossing point with one sum:

> **Extra cost at the start ÷ saving on each one = the number at which they are equal**

Here, £120 ÷ 6p = 2,000 pages.

It takes two minutes, and it settles arguments that can run for weeks. The person who wants the cheap one and the person who wants the good one are often both right, for different quantities. Ask each of them: *"How many are you picturing?"*

If the answer is close to the crossing point, do not agonise. Either choice will do. If the costs run on for many years, remember from Chapter 8 that later money counts for less.

---

## Look hardest at the cost of a visit

In a great deal of work, the largest hidden cost is a person having to go somewhere, or stop what they are doing, to put something right.

A wrong delivery costs more than the parcel. A confusing form costs more than the paper. Multiply the cost of one such event by how often it happens, and the answer is often the biggest number on the page.

Two questions bring it down. *How could we stop this happening?* And, when it does happen, *how could we put it right without a visit?*

---

## Automation and AI have whole-life costs too

> **Where the rest is:** *Firmitas* (Chapter 18) covers who is accountable for AI, *Venustas* (Chapter 13) covers keeping the result understandable, and the [AI Engineering Playbook](../../ai-playbook/index.md) brings the three books together. This section is only about what it costs.

A tool that writes a report in ten seconds seems to make the report free. It has only made the typing free. Count four costs:

1. **Asking well.** Somebody has to explain what is wanted, clearly enough to get a useful answer.
2. **Checking.** Somebody has to read the result with care. This can take longer than checking a trusted colleague's work, because a machine's mistakes look so confident.
3. **Living with it.** If the tool produces three times as much material, somebody has to look after three times as much, for years.
4. **Running it.** Licences, set-up and upkeep.

If the time saved is bigger than all four together, go ahead gladly. If the work has only moved from the writer to the checker, nothing has been saved.

---

## An engineering example

A company makes a small sensor for £42. Sending a technician to look at one costs £180, which is more than four new sensors.

Suppose that there are 100,000 in use, and each year 2% of them go quiet. That is 2,000 visits, or £360,000 a year. Now suppose that in half of those cases nothing was wrong with the sensor. The signal was poor, or a cable was loose.

If the sensor could report a weak signal or a lost connection, those thousand visits could be avoided. That is £180,000 a year, and adding the feature costs £35,000 once.

In a meeting about the price of the sensor, the feature looks like a luxury. On a page with all eight costs, it pays for itself in about ten weeks.

---

## Where to start on Monday

1. Take something your team is about to buy or build. Write the eight costs down the side of a page.
2. Fill in every row, with guesses where you must. Mark the guesses.
3. Find the biggest number that nobody had mentioned.
4. Ask whose budget it falls on, and invite that person to the next discussion.

Chapter 10 adds the cost that appears on no list at all: the cost of being late.

The [planning guideline](../../guidelines/planning-delivery-and-improvement.md) has the eight costs in detail for connected products, with worked figures. Appendix D translates them for software teams.
