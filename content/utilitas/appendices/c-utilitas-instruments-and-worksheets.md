---
title: "Appendix C: Utilitas Instruments and Worksheets"
---

# Appendix C: Utilitas Instruments and Worksheets

Here are eight short worksheets and a score sheet. Sections 3 and 7 also have the working for the examples in Chapters 8 and 12.

Copy the ones you need, and change the words to suit your work. Use ranges, and mark your guesses. A page of honest guesses is far more use than a page of exact figures that nobody believes.

The website has [longer versions for engineering teams](../../templates/trilogy-utilitas.md), in a form that you can keep with your code.

```steps cols=4
What do they need? | Four numbers (1) and five checks (2) | blue
Is it worth it? | The whole cost (3), and asking for the money (8) | green
How shall we do it? | Reuse, adapt, buy or build (4), and a fixed price (5) | amber
What comes first? | The order, and when to stop (6), and a test (7) | #534AB7
```
[[CAPTION:Figure]] Which worksheet answers which question.

---

## 1. What people need, in four numbers

*Goes with Chapters 6 and 7. The example is the clinic in Chapter 6.*

| Write | For example |
| :------------------------ | :--------------------------------------------------- |
| Who has the problem, and what it costs them | Patients. Some give up and go home |
| **Who went to watch, and when** | Two of us, on Monday and Friday mornings |
| Today | A wait of 12 minutes |
| The floor. Worse than this has failed | 5 minutes |
| The target | 2 minutes |
| **The ceiling. Stop here** | 1 minute |
| The cheapest way to find out that we are wrong | Try a second person at the desk for a week |

[[CAPTION:Table]] One need, on one page. Add another set of four numbers for each thing that matters.

---

## 2. Five checks before you agree

*Goes with Chapters 2, 7 and 13. This example is an invented sensor for railway wagons.*

| Ask about | Included | Not included | If you want it |
| :------------------- | :------------------- | :------------------- | :------------------- |
| **Where it joins on** | It sends readings to one agreed address | Setting up your maintenance system | £85,000, and six weeks |
| **Where it will live** | −25 °C to +70 °C, and rain | Places with explosive gas | £145,000 |
| **What happens when something fails** | It keeps three days of readings | A satellite link | A price for each unit |
| **Who looks after it** | It reports its own faults | Sending somebody to change one | £9 a unit, each year |
| **How long it must last** | Five years of security updates | A new radio when the network closes | A yearly fee |

[[CAPTION:Table]] The third column prevents the argument, and the fourth keeps the conversation friendly.

---

## 3. The whole cost, and whether it pays

*Goes with Chapters 8, 9 and 14.*

Fill in every row, three times over. Write "nothing" if a row really is nothing.

| | Poor | Likely | Good |
| :------------------------------------------- | :-------: | :-------: | :-------: |
| How many, or how often | | | |
| 1. Designing it | | | |
| 2. Getting ready | | | |
| 3. Making each one | | | |
| 4. Setting up each one | | | |
| 5. Running it | | | |
| 6. Helping and fixing | | | |
| 7. Keeping it fit for use | | | |
| 8. Ending it | | | |
| What comes in, or is saved | | | |
| **What is left, in today's money** | | | |

[[CAPTION:Table]] Eight costs and one income. Do the same for doing nothing, which is rarely free.

Then add three lines underneath.

- **The break-even point:** what has to be true for this to pay?
- **The biggest guess:** which one could sink it?
- **What we will do about that guess** before we spend the rest:

### The working for the scanner in Chapter 8

This is the invented scanner from the end of Chapter 8, at a discount rate of 12%. The same number is sold each year for five years.

| | Poor | Likely | Good |
| :------------------------------------- | --------: | --------: | --------: |
| Spent before the first sale | £880,000 | £700,000 | £620,000 |
| Sold each year | 3,600 | 7,600 | 13,000 |
| Left from each one sold | £56 | £64 | £68 |
| Running cost each year | £135,000 | £115,000 | £125,000 |
| Disposal, in year 5 | £30,000 | £55,000 | £85,000 |
| **What is left, in today's money** | **−£657,000** | **+£608,000** | **+£2,068,000** |

[[CAPTION:Table]] Three complete stories. In each column, everything is poor, likely or good together.

Here is the likely column, worked through year by year. Selling 7,600 at £64 brings in £486,400. Take away £115,000 to run it, and £371,400 is left. Year 5 also pays for disposal.

| Year | Money in or out | Multiply by | In today's money | Total so far |
| :-------: | -------------: | :-----------: | -------------: | -------------: |
| 0 | −£700,000 | 1.000 | −£700,000 | −£700,000 |
| 1 | £371,400 | 0.893 | £331,600 | −£368,400 |
| 2 | £371,400 | 0.797 | £296,100 | −£72,300 |
| 3 | £371,400 | 0.712 | £264,400 | £192,000 |
| 4 | £371,400 | 0.636 | £236,000 | £428,100 |
| 5 | £316,400 | 0.567 | £179,500 | **£607,600** |

[[CAPTION:Table]] The likely case, to the nearest £100. The total passes zero early in year 3.

The figures in the third column come from the discount rate. For year 2, divide 1 by 1.12, and then by 1.12 again. In symbols, where $CF_t$ is the money in year $t$ and $r$ is the rate:

$$\text{Net present value} = \sum_{t=0}^{N} \frac{CF_t}{(1 + r)^t}$$

```chart type=waterfall title="Likely case: from income to what is left, £k in today's money" unit="k" height=340
Income | =2794
Designing it | -580
Getting ready | -120
Making each one | -1027
Setting up each one | -14
Running it | -162
Helping and fixing | -90
Keeping it fit for use | -162
Ending it | -31
What is left | =608
```
[[CAPTION:Figure]] The same likely case, split into the eight costs of Chapter 9 (£k, in today's money).

Last, move one guess at a time from its poor value to its good one, and leave the others alone.

```chart type=bar title="How far each guess moves the answer, £k" unit="" height=240
How many are sold (18,000 to 65,000) | 2168
What is left from each one (£56 to £68) | 329
Spent before the first sale (£880k to £620k) | 260
Running cost (£135k to £115k a year) | 72
```
[[CAPTION:Figure]] How far each guess moves the answer, in £k. Sales matter more than everything else together, and no other guess takes the answer below zero by itself.

That is why the board in Chapter 8 paid to find out about sales first.

---

## 4. Reuse, adapt, buy or build

*Goes with Chapter 11. Work down the list, and stop asking about anything that does not fit.*

| | Does it fit, here? | Whole-life cost | Who can look after it? | How hard to leave? |
| :------------------- | :--------------- | :--------------- | :--------------- | :--------------- |
| **Reuse** what we have | | | | |
| **Adapt** what we have | | | | |
| **Buy** one | | | | |
| **Build** one | | | | |

[[CAPTION:Table]] Four choices, in the order to try them.

- **Where was it used before, and how is our place different?**
- **What we chose, and why:**
- **Why not each of the others:** one line each.

---

## 5. Before you give a fixed price

*Goes with Chapter 13.*

- [ ] We have tested the biggest doubt.
- [ ] The offer says what is included, and what is not.
- [ ] We priced the average result, and not the likeliest. Nobody has cut that figure since.
- [ ] Everything that the customer must do has a date, and we get extra time if they are late.
- [ ] The person who will do the work has signed too.

**Say no if any of these is true**, unless the person at the top puts their name to the risk.

- [ ] The date is earlier than our best case, and there are penalties.
- [ ] They will not let us say what is not included.
- [ ] We would lose money over the whole life of the job, if it went as we expect.

---

## 6. What comes first, and when to stop

*Goes with Chapters 10 and 15. The figures are invented.*

| Job | A week's delay costs | Weeks left | Score | Will it bring in more than it costs to finish? | Decision |
| :--------------- | :-------: | :-----: | :-------: | :------------------- | :----------- |
| Fix the fault | £32,000 | 2 | 16,000 | Yes | First |
| The new product | £48,000 | 12 | 4,000 | Yes. Two hospitals have signed | Second |
| The old website | £6,000 | 14 | 430 | No. It would lose £90,000 | **Stop** |

[[CAPTION:Table]] The score is the cost of a week's delay divided by the weeks left. Do not count money that has gone already.

- **Who is everybody waiting for, and how many jobs can they handle at once?**
- **If we start something, what stops?**
- **What did we say would make us stop each one?**

---

## 7. A test

*Goes with Chapter 12. Fill it in before you run the test.*

| Write | For example |
| :------------------------ | :--------------------------------------------------- |
| The decision that depends on it | Glue the case, or bolt it |
| What we would do without a test | Bolt it |
| The question | Does the glue survive being washed down with strong chemicals? |
| The most we will spend, in money and time | £19,000, and two weeks |
| **If it passes, we will...** | Use glue |
| **If it fails, we will...** | Use bolts |
| How it could mislead us | Two weeks of washing is not the same as two years |

[[CAPTION:Table]] If the two answers in bold are the same, you do not need the test.

### The working for the glued case in Chapter 12

Each figure is the extra cost, compared with a glued case that never fails.

| Choice | Working | Average cost |
| :----------------- | :------------------------------------------------------ | ----------: |
| Glue, with no test | 0.30 × £950,000 | £285,000 |
| Bolts, with no test | £120,000 parts + £40,000 tools + £10,000 remaining risk | £170,000 |
| Test, then choose | £19,000 test + 0.70 × £19,000 + 0.30 × £170,000 | £83,300 |

[[CAPTION:Table]] The three choices. The test saves £170,000 − £83,300 = £86,700.

- **The test** costs £14,000 for the laboratory, and half a week of delay at £10,000 a week.
- **The second £19,000** is a different figure that happens to match. It is the risk that is left after a pass: 2% of £950,000.
- **A weak test is worth much less.** Suppose that 15% of the cases that pass still fail in use. The remaining risk grows to £142,500, and the average cost to £169,750. The test has then saved almost nothing.

---

## 8. Asking for the money

*Goes with Chapter 16. The example is the one in that chapter.*

| Write | For example |
| :------------------------ | :--------------------------------------------------- |
| **What it costs us now, each year** | Slow releases £252,000, sorting faults £135,000, risk of a failure £75,000. About £462,000 |
| What it would take | £72,000 to £117,000, for the worst fifth of the problem |
| What we would get back | £260,000 to £340,000 a year |
| When it pays for itself | In about four months |
| **How we will show that it worked** | Within two releases, the checks take 4 days in place of 18 |

[[CAPTION:Table]] A request for money, in five lines. Start with the first one.

---

## 9. The questions from Chapter 18, on one sheet

Score 2 if you do it every time, 1 if you sometimes do, and 0 if you rarely do or cannot show it. Chapter 18 has the full questions, and says where to look for each one.

| | In a few words | Score |
| :---: | :------------------------------------------------------------ | :-----: |
| | **Do we know what people need?** | |
| 1 | The people who made it watched somebody use it first | |
| 2 | We describe success with four numbers | |
| 3 | We stop when it is good enough | |
| 4 | We plan for fitting, faults and repairs | |
| 5 | When somebody asks for a solution, we look for the problem | |
| | **Do we agree clearly, and say no when we should?** | |
| 6 | We look for the gaps before we sign | |
| 7 | New work has a short first stage before the price is fixed | |
| 8 | We test the biggest doubt before we give a fixed price | |
| 9 | The price includes something for risk, and it survives | |
| 10 | We have written reasons to walk away, and we use them | |
| | **Do we look at the whole cost?** | |
| 11 | Plans show a bad, a likely and a good result | |
| 12 | Plans include everything, from first design to disposal | |
| 13 | One budget can spend more so that another saves a lot more | |
| 14 | We count the cost of checking what AI makes | |
| 15 | We know the two guesses that could sink the plan | |
| | **Do we know what time and knowledge are worth?** | |
| 16 | We know what a week's delay costs on each piece of work | |
| 17 | We decide quickly whether to pay for speed | |
| 18 | We look first for something to reuse, adapt or buy | |
| 19 | We could change a supplier without rebuilding everything | |
| 20 | We set a limit on each test | |
| | **Do we choose, stop and check?** | |
| 21 | We limit how much we start | |
| 22 | When something urgent arrives, we say what it pushes aside | |
| 23 | Each large piece of work has an agreed point at which we stop | |
| 24 | We measure what changed for people, and check for harm | |
| 25 | We go back later and compare the plan with what happened | |
| | **Total** | **/ 50** |

[[CAPTION:Table]] The score sheet.

Then find your stage. Chapter 18 explains each one.

- **0 to 16:** Stage 1: see
- **17 to 25:** Stage 2: count
- **26 to 37:** Stage 3: choose
- **38 to 50:** Stage 4: keep learning

**Question 26, for you alone:** what did I keep polishing, what did I make somebody else pay for, and what did I keep going because stopping would have been embarrassing?
