---
title: "Chapter 12: Decision-Making Under Uncertainty and the Value of Information"
---

# Chapter 12: Decision-Making Under Uncertainty and the Value of Information

Before you paint a whole room, you try the colour on one wall. It costs a tester pot and an afternoon. You do it because repainting the room would cost far more, and because the result might change your mind. If you had already decided to use that colour whatever it looked like, the tester would be a waste of money.

People argue about tests like this all the time. One side says that testing only delays the real work. The other would like to go on testing for ever.

Both are guessing. **Finding something out has a value, and you can work out roughly what it is.** Then you know whether to pay for it.

---

## First, can you change your mind later?

Some doors open both ways. If you do not like the room, you walk out again. Others lock behind you.

```compare
| It opens both ways | It locks behind you
For example | Moving the desks, trying a new form | Signing a ten-year lease, knocking down a wall
If you are wrong | You change it back next week | You pay for years
What to do | Decide today, and see how it goes | Find out more before you go through
```
[[CAPTION:Figure]] Two kinds of decision. Most are the first kind, and we often treat them like the second.

If you can change it back cheaply, do not study it. Choose something sensible and try it. The rest of this chapter is about the other kind.

You can sometimes turn one kind into the other. Rent for six months before you buy. Try it in one shop before you try it in forty.

---

## What a risk costs, on average

This example is invented.

A village is planning a summer fair. If it rains and there is no marquee, the fair loses £3,000. The chance of rain is about three in ten. A marquee costs £600 to hire.

Should they hire one? Multiply the loss by the chance of it.

- **Without a marquee:** £3,000 × 0.3 = £900, on average.
- **With a marquee:** £600, whatever the weather.

On average the marquee is cheaper, so hire it. The £900 is called the **expected cost**. No single fair will ever lose exactly £900. It is what you would lose per fair if you held a great many of them.

---

## What it is worth to find out

There is a third choice. For £50, the hire company will hold the marquee until Thursday. By then the forecast will be good. If it says rain, the village pays the £600. If it says dry, they let the marquee go.

```mermaid
flowchart LR
    D{{"What do<br>we do?"}} --> A["No marquee<br>about £900"]
    D --> B["Hire it now<br>£600"]
    D --> C["Pay £50 and<br>wait for Thursday"]
    C -->|"Rain, 3 in 10"| R["Hire it<br>£600"]
    C -->|"Dry, 7 in 10"| S["Let it go<br>£0"]

    style D fill:#FAEEDA,stroke:#854F0B,color:#633806
    style A fill:#FCEBEB,stroke:#A32D2D,color:#791F1F
    style B fill:#F1EFE8,stroke:#5F5E5A,color:#2C2C2A
    style C fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style R fill:#F1EFE8,stroke:#5F5E5A,color:#2C2C2A
    style S fill:#E1F5EE,stroke:#0F6E56,color:#085041
```
[[CAPTION:Figure]] The third choice buys time to find out.

The average cost of waiting is £50, plus three-tenths of £600. That is £230.

The best that they could do without the forecast was £600. So finding out saves £370 on average, and it costs only £50. The proper name for this is the **value of information**.

---

## When the test can be wrong

Forecasts are not perfect. Suppose that one "dry" forecast in twenty turns out wet. The village will sometimes be caught without a marquee, and that adds about £105 to the average. Waiting now costs £335. It is still much better than £600.

Now suppose that the forecast is wrong half the time. It would tell them almost nothing, and they should hire the marquee today.

So ask two questions about any test. **If it says yes, how often will it be wrong? If it says no, how often will it be wrong?** A weak test can be worse than none, because people stop worrying after it.

---

## Where the chances come from

"Three in ten" is a guess, and people are bad at guessing chances. Most of us are far too sure of ourselves. Douglas Hubbard, who writes about measurement, suggests a simple check.

Imagine a bag with ten balls, and three of them are red. You can win £100 in one of two ways:

- you draw a red ball from the bag, or
- it rains on the day of the fair.

Which bet would you take? If you would take the rain, you believe that the chance is higher than three in ten. Put another red ball in the bag, and ask again. When you cannot choose, count the red balls. That is your honest estimate.

It takes two minutes, and it works well in a meeting.

---

## Three rules

**If the answer would not change what you do, do not ask.** Perhaps the fair has to have a marquee anyway, to keep the sun off. Then the forecast is worth nothing, however good it is.

**Do not pay more to find out than you could lose by guessing.** Two months of study makes no sense if the two choices are only £500 apart. Agree the limit before you start.

**Ask the most frightening question first.** If something could sink the whole plan, find out in the first month, when little has been spent. People tend to do the opposite. They begin with the easy parts, because progress feels good.

---

## An engineering example

This example is invented.

A company is about to make 40,000 light switches for food factories, where everything is washed down with strong chemicals. The case can be glued or bolted. The glued one is cheaper. The engineers think that there is a 30% chance that it will crack after a year or two, and replacing them all would cost £950,000.

Bolted cases add £160,000 to the cost of the job, and a small risk brings that to £170,000. Some people want to save the money. Others want to be safe.

There is a third choice. For £19,000, including a short delay, they can wash twenty sample cases in the same chemicals for two weeks. If the samples survive, they use glue, and accept a small risk that is left. If not, they use bolts.

```chart type=bar title="Average cost of each choice" unit="k" height=240
Use glue and hope | 285
Use bolts | 170
Test, then choose | 83
```
[[CAPTION:Figure]] Cost in thousands of pounds. The test is the cheapest choice, even after paying for it.

The argument had been about glue and bolts. The best answer was to spend two weeks finding out.

[Appendix C](../appendices/c-utilitas-instruments-and-worksheets.md) has the working, and a short form for proposing a test.

---

## Try it on your own work

1. What are you about to decide? Could you change it back, and what would that cost?
2. Are you studying something that you could simply try?
3. What is the most frightening thing that you do not know?
4. What is the cheapest way to find out?
5. If the answer came back tomorrow, would you do anything differently?
