---
title: 'Chapter 6: Quantified Intent, Customer Line of Sight, and "Good Enough"'
---

# Chapter 6: Quantified Intent, Customer Line of Sight, and "Good Enough"

"I would like a quick lunch," says a visitor. You take them to a restaurant where the food comes in twenty-five minutes. They wanted a sandwich in five.

Nobody lied. "Quick" is not a number, so each of you supplied your own.

Two questions need an answer before you plan anything:

1. **What do these people need, and how would we know that we had helped?**
2. **At what point would making it better stop being worth it?**

Skip the first, and you make the wrong thing. Skip the second, and you never finish.

---

## Go and watch

The best way to find out what people need is to stand beside them while they work. Asking is not enough. People leave out what they are used to, such as the cold, the noise, or the step that everybody skips.

Managers sometimes worry that the visitors will promise too much. Three simple rules prevent that.

```steps cols=3
Go to where it happens | A meeting room tells you what people think they do. Go to the ward, the shop floor or the yard | blue
Look, and do not promise | Tell both sides beforehand. You are there to learn. Nothing gets agreed today | amber
Include whoever repairs it | The cleaner, the fitter and the help desk know what goes wrong | green
```
[[CAPTION:Figure]] Three rules for a visit.

Send at least two people, and choose people who will do the work. Two people notice different things. Someone who has seen it for themselves will also make better choices later, when nobody is there to ask.

Two days is usually enough. It is hard to think of a cheaper way to save months.

---

## Turn the wish into four numbers

Take a clinic that wants "shorter waits at reception". That could mean anything. So ask for four numbers.

| The number | What it means | At the clinic |
| :--------------- | :----------------------------------------- | :----------------------- |
| **Today** | How it is now | 12 minutes |
| **The floor** | Worse than this, and it has failed | 5 minutes. Some people give up |
| **The target** | What you are aiming for | 2 minutes. Nobody complains |
| **The ceiling** | Better than this, and nobody notices | 1 minute |

[[CAPTION:Table]] Four numbers in place of one adjective.

The first three are familiar, and Tom Gilb has been teaching people to write them for decades. The fourth is the one that people forget. **It tells you when to stop.** If the wait is one minute, spend your money on something else.

If you do not know a number, guess, and write "guess" beside it. A wrong number gets corrected. An adjective gets nodded at.

---

## Good enough does not mean poor

Some managers say "good enough" when they mean "skip the checks". That is not what it means here. Something is good enough when all three of these are true:

1. **It works for the people who use it**, on a bad day as well as a good one.
2. **It is safe and sound**, with no known faults kept quiet.
3. **Somebody else can look after it.** This is what *Venustas* is about.

If one is missing, you have not finished. If all three are true, stop. Stopping takes discipline too, and often more than going on.

---

## An engineering example

FreightSense, from Chapter 1, needed a crew to link each sensor to its wagon. The contract gave no time for it. Here is what one night in the yard would have told them.

```threshold
span: Fails | The wagon has already moved | red | 60
pin: Floor: 90 s | red
span: Acceptable | It works, but it slows the crew | amber | 45
pin: Target: 45 s | green
span: Worth paying for | It fits the job | green | 15
pin: Ceiling: 30 s | grey
span: Stop here | Faster saves nobody any time | grey | 30
```
[[CAPTION:Figure]] Time to link one sensor, falling from left to right. The crew walk for forty seconds between wagons, so going below thirty is no help.

The screen in the office took forty seconds, which looks fine. In the yard, with gloves on, it could not be done in ninety. The floor would have shown that on the first day.

The other three numbers for the product were just as useful.

| What mattered | Today | Floor | Target | Ceiling |
| :------------------------- | :-------- | :--------- | :--------- | :--------- |
| Battery life | 14 months | 60 months | 72 months | 84 months |
| False alarms, for every 1,000 wagons each day | 14 | 0.5 | 0.1 | 0.02 |
| Sensors that the system can handle | 5,000 | 40,000 | 100,000 | 150,000 |

[[CAPTION:Table]] The other targets. Each number has a reason.

The battery has a floor of 60 months because the wagon is overhauled every five years, and the battery can be changed then. The last ceiling is every wagon that could ever carry a sensor. The team that built for ten million would have known to stop.

---

## Try it on your own work

1. What adjective is doing the work of a number in your current plan?
2. Write the four numbers for it. Which one was hardest?
3. Have you passed the ceiling on anything?
4. Who could you spend a morning with, watching?

Chapter 7 turns numbers like these into something that you can test.
