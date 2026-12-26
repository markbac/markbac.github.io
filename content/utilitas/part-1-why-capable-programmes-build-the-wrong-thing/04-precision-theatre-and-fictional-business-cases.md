---
title: "Chapter 4: Precision Theatre and Fictional Business Cases"
---

# Chapter 4: Precision Theatre and Fictional Business Cases

If someone told you that it will be 14.37 degrees at noon on this day next year, you would not trust them more because of the decimals. You would trust them less.

Yet many large decisions rest on exactly that kind of number. A spreadsheet says that a new product will earn £3,418,620.45 over five years. People argue about the travel budget, trim something to lift the total, and approve it.

Nobody in the room believes the 45 pence. But once the plan is approved, the guesses inside it harden. They become budgets, price limits and promises, and people have to live with them for years.

This is **precision theatre**: exact sums done on guesses that nobody has examined. It looks like control, and it hides the risk.

The sums themselves are usually right. The trouble is what goes into them, and what happens afterwards. This chapter covers four ways that it goes wrong.

---

## 1. One number hides a wide range

Suppose that you want to open a café. You guess eighty customers a day, spending £6 each, opening in May. Each guess is reasonable. The plan shows a profit.

But it might be fifty customers or a hundred and ten. The builders might finish in August. When you put the guesses together, the doubt does not disappear. It piles up.

It also leans one way. Work often finishes late and rarely finishes early. When it is late you pay for longer, and you start earning later. So the true average is usually worse than the plan built from "most likely" numbers.

```compare
| One number | An honest range
What it says | £3,418,620.45 | A loss of £0.4m to a gain of £4.1m
How it feels | Safe | Uncomfortable
What you learn | Nothing | It depends mostly on the opening date
What you do next | Approve it | Find out more about the date
```
[[CAPTION:Figure]] The same plan, told in two ways. Only the second one tells you what to do next.

Chapter 8 shows how to write a range that people will accept.

---

## 2. One budget saves and another pays

A landlord fits the cheapest boiler, and the tenant pays the gas bill. The landlord saved money. The household did not.

Large organisations do this to themselves. One department pays to design a thing, another to make it, and another to look after it. Each has its own budget and its own target. So each can save money by handing a cost to the next.

These four examples are invented, but you will recognise them.

| What was cut | Who looked good | Who paid later |
| :--- | :--- | :--- |
| £45k for a machine to test each unit | The design budget | The factory paid £320k to test by hand |
| £96k by fitting a little less memory | The product's profit margin | Support paid £450k to work around the shortage |
| £110k by reusing an old part that did not fit | The project sponsor | Running costs rose by £580k |
| £30k for a way to diagnose faults | The launch date | The service team paid £750k for visits that found nothing |

[[CAPTION:Table]] Four savings that were moved, not made.

Put the savings next to the bills, and the size of the mistake is plain.

```chart type=bar title="Saved now against paid later, £k" unit="k" colours=green,red
series: Saved now, Paid later
Testing machine | 45 | 320
Memory | 96 | 450
Old part reused | 110 | 580
Fault diagnosis | 30 | 750
```
[[CAPTION:Figure]] The same four decisions, drawn to one scale.

Together they saved £281k and cost £2.1m. Every one of them was applauded at the time, because nobody was looking at the whole bill.

---

## 3. Money already spent keeps bad ideas alive

You have paid £60 for a theatre ticket, and by the interval you are bored and cold. The £60 has gone whether you stay or leave. The only question is how to spend the next hour.

Most of us stay. Organisations do the same with far more money. A project has cost £900,000. Then the team learns that half the customers have gone elsewhere. The sensible question is whether the *rest* of the money is worth spending. The question people ask is, "How can we stop now, after all that?"

So the project continues, year after year. The largest cost is usually hidden. Good people are busy with something that should have ended, and a better idea is waiting for them.

The cure is to agree in advance what would make you stop, before anybody has pride at stake. Chapter 15 shows how.

---

## 4. Nobody goes back to check

A weather forecaster finds out the next day whether they were right. That is how they get better.

Hardly anybody does this for a business case. The product ships, the sales team moves to next year's target, and the results disappear into a larger total. Two years later nobody compares the plan with what happened. So the next plan uses the same hopeful guesses.

Without that check, the plan stops being a forecast. It becomes a piece of writing whose purpose is to be approved.

---

## What to do instead

You do not need a bigger spreadsheet, and engineers do not need to become accountants. Three habits do most of the work.

1. **Check it on the back of an envelope first.** Before you write twenty pages, spend twenty minutes. If the rough numbers only work when everything goes well, the careful ones will not save you.
2. **Put the whole bill on one page.** Include making it, running it, fixing it and getting rid of it, whichever department pays (Chapter 9).
3. **Find the one or two guesses that matter.** Usually most of them hardly change the answer. Test the ones that do, cheaply and early. Write down what result would make you stop.

```mermaid
flowchart LR
    A["Rough check on<br>an envelope"] --> B["The whole bill,<br>as a range"]
    B --> C["Which guess<br>matters most?"]
    C --> D["Test it<br>cheaply"]
    D --> E{"Still worth<br>doing?"}
    E -->|Yes| F["Go on, and<br>check later"]
    E -->|No| G["Stop, and be<br>glad you asked"]

    style A fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style B fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style C fill:#EEEDFE,stroke:#534AB7,color:#3C3489
    style D fill:#EEEDFE,stroke:#534AB7,color:#3C3489
    style E fill:#FAEEDA,stroke:#854F0B,color:#633806
    style F fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style G fill:#F1EFE8,stroke:#5F5E5A,color:#2C2C2A
```
[[CAPTION:Figure]] An honest business case is a way of finding out. It is not a way of getting permission.

---

## An engineering example

This example is invented.

A team wants to build a sensor that warns farmers when a water trough is empty. The plan shows a profit of £612,000 over five years. The board asks for a range instead.

The team comes back with a loss of £200,000 to a gain of £1.1m. Nearly all of the difference comes from one guess: how long the battery lasts. At five years the product earns well. At two years the visits to change batteries eat everything.

So the team spends £9,000 and six weeks testing batteries in a cold store. The answer is about three years. A larger battery adds £1.60 to each unit and gives six.

The first plan contained a guess about the battery too. It was in row 47, and nobody had mentioned it.

---

## Try it on your own work

1. Take the last plan that you approved. Which number in it are you least sure of?
2. What happens to the answer if that number is half as good?
3. Where in your organisation does one budget save money that another one pays?
4. Is there anything that you would not start today, but are still doing?
5. Find a plan from two years ago. How close was it?

Chapter 5 brings the first four chapters together, and sets out the twelve principles of *Utilitas*.
