---
title: "Chapter 20: When the Pillars Pull Apart"
---

# Chapter 20: When the Pillars Pull Apart

The roof of a village hall is leaking. The Christmas fair is three weeks away, and it pays for most of the hall's year. A patch costs £900 and takes two days. A new roof costs £24,000, takes six weeks, and closes the hall.

The treasurer wants the patch, because without the fair there is no money for any roof. The roofer wants the new roof, because the old one has been patched four times. A third trustee has a different question: will a patch hold if it snows with two hundred people inside?

All three are right. The treasurer is speaking for *Utilitas*, the roofer for *Venustas*, and the third trustee for *Firmitas*.

These books have mostly shown the three pillars helping each other. Over the years they do. On a given Tuesday they may not, and someone has to choose. This chapter is about choosing well.

---

## Why good aims conflict

Each pillar asks a different question, and each one's bill arrives at a different time.

| Pillar | It asks | If you ignore it, the bill arrives |
| :--- | :--- | :--- |
| ***Utilitas*** (useful) | Is this worth having, and worth having now? | Soon: the sale, the season or the chance is gone |
| ***Firmitas*** (solid) | Will it hold, and can we keep our word? | On a bad day: a failure, or a broken promise |
| ***Venustas*** (well made) | Will the next person be able to look after it? | Slowly: every later change costs a little more |

[[CAPTION:Table]] Three questions, and when each one's bill arrives.

That difference in timing causes most of the trouble. The nearest bill is the easiest to see, so it usually wins, even when it is the smallest. The slow bill has no date on it, so it is the easiest to put off.

Four conflicts come up again and again.

```compare
| The pull one way | The pull the other way
Useful now or well made | "The customer needs it by the 1st." | "Do it that way and we will be tidying up for a year."
Solid or useful | "We cannot honestly promise that date." | "Then we will lose the work."
Well made or useful | "One more month and it will be right." | "It was good enough a month ago."
Solid or well made | "Change nothing until after the launch." | "The design is wrong, and it is cheaper to fix today."
```
[[CAPTION:Figure]] Four common conflicts. Neither side is being foolish.

---

## First, check that the conflict is real

Many conflicts are only two fixed plans facing each other. Before choosing between them, look for a third.

- **Do less of it.** Can one part be ready on time and done properly, with the rest to follow?
- **Do it in a different order.** Can the risky or lasting part go first, and the visible part later?
- **Ask what the date is for.** "By the 1st" may mean the whole thing, or only something to show.
- **Ask what "properly" is for.** The careful version may protect against something that will never happen here.

At the village hall, someone asked what the fair needed. It needed a dry main room. The leak was over the kitchen. The fair could run with the kitchen closed and a hired food van outside. That did not settle the roof, but it took away the deadline.

If a third plan exists, take it. The rest of this chapter is for when it does not.

---

## Four questions, in this order

The order matters. The early questions can end the discussion, and they should be asked before anyone mentions money.

```mermaid
flowchart LR
    A{"Could it hurt,<br>break the law<br>or mislead?"} -->|Yes| S["Stop. This one<br>is not for trading"]
    A -->|No| B{"Can we<br>undo it?"}
    B -->|No| L["Slow down and<br>learn more first"]
    B -->|Yes| C["Price both.<br>Choose, contain it,<br>write down the payback"]
    L --> C

    style S fill:#FCEBEB,stroke:#A32D2D,color:#791F1F
    style L fill:#FAEEDA,stroke:#854F0B,color:#633806
    style C fill:#E1F5EE,stroke:#0F6E56,color:#085041
```
[[CAPTION:Figure]] Four questions for choosing between two good aims.

**1. Could this hurt someone, break the law or mislead anyone?** If so, that settles it. Safety, legal duties and honesty are not weighed against a sale. If the patch might not hold under snow, the hall stays shut when it snows, whatever the fair is worth.

**2. Can we undo it if we are wrong?** A choice you can reverse next month deserves an hour of thought. A choice you cannot reverse deserves a test, a second opinion or a small trial first.

**3. What does each choice cost, now and later?** Put a rough figure on both sides. Include the slow bill, because nobody else will. A guess written as a range is better than a strong feeling.

**4. How do we contain what we gave up, and when do we put it right?** One pillar is going to lose this time. Keep the damage in one place, and agree the date and the money for the repair before you start.

*Utilitas* does most of the work in question 3, *Venustas* does the containing in question 4, and *Firmitas* makes sure that the repair happens.

---

## A worked example

This example is invented, and the figures are round.

A software team is building a booking system for a holiday company. The booking season opens in four weeks. A clean version takes seven weeks. A version with a shortcut takes four, and tidying up afterwards costs about £18,000. Each week of the season is worth £45,000.

Nobody can be hurt, and the shortcut can be undone. So the choice comes down to price.

```chart type=bar title="What each choice costs" unit="k" colours=#534AB7
Wait three weeks for the clean version | 135
Open on time, then tidy up | 18
```
[[CAPTION:Figure]] The two choices, in thousands of pounds. Waiting costs three weeks at £45,000.

The shortcut wins easily. The team keeps it behind one small part of the system, so that nothing else comes to depend on it. The tidying goes into the next month's plan, with its £18,000 already agreed.

Now change one number. If a week were worth £5,000, waiting would cost £15,000, and the clean version would win. The two choices are equal at £6,000 a week. **The principle did not change. The price did.** This is why "we always do it properly" and "the customer always comes first" are both poor rules.

There is one more sum to do. Suppose that nobody ever tidies up, and the shortcut wastes £4,000 of effort a month. After about 34 months, it has cost as much as waiting would have. The shortcut was only a good decision if someone keeps the second half of the promise.

---

## Decide once, and write it down

A conflict that nobody settles does not go away. It gets settled by whoever is working late that night, and no one else finds out.

So name one person to decide. That person hears from someone who speaks for each pillar. The side that loses helps to write the terms, because it knows best what has to be put right. *Firmitas* has [four conditions for a fair shortcut](../../firmitas/part-2-the-framework/13-architecture-change-and-technical-debt-governance.md), and they work for any of these conflicts.

Five lines are enough for the record:

> **We chose:** to open on the 1st with the shortcut in the payment step.
>
> **We gave up:** a clean design, for now.
>
> **Because:** waiting would cost about £135,000, and tidying up costs about £18,000.
>
> **We put it right by:** the end of next month. The time is in the plan.
>
> **Agreed by:** the sales lead and the technical lead.

---

## Watch for the pillar that always loses

One shortcut is a decision. Ten in a row are a habit.

Look back over your last ten conflicts and count which side gave way. A mix is healthy. If the same pillar lost nearly every time, the choices were not really being made one at a time.

- **If *Venustas* always loses,** each decision may look sensible, and the whole thing will still slow down.
- **If *Utilitas* always loses,** you are building for yourselves.
- **If *Firmitas* always loses,** you are relying on luck, and on people working late.

The answer is not to make the losing side win the next one regardless. Ask why it has no voice. Often nobody in the room speaks for it, or its bill never appears on the page.

---

## Try it on your own work

1. Pick one argument your team keeps having. Which two pillars are pulling?
2. Is there a third plan that does less, or does it in a different order?
3. Could either choice hurt someone, or be impossible to undo?
4. What would each choice cost this month, and over the next three years?
5. Who decides, and where is it written down?
6. Think of the last shortcut you agreed. Has the repair been done?

At the village hall, the fair went ahead with the kitchen shut. The trustees had the roof patched to keep the rain out, and agreed to close the hall on snowy days. They put the fair's profit into a roof fund, with a date for the work in June. The patch was right for December. The date made it right for the hall.

Chapter 21 closes the trilogy by putting the three pillars back together.
