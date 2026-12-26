---
title: "Chapter 11: Verification as Craft: Quick Checks First, Real Conditions Last"
---

# Chapter 11: Verification as Craft: Quick Checks First, Real Conditions Last

Ask a team why nobody has tidied up the part of the product everyone complains about. You will rarely hear *"we like it messy."* You will hear: *"Changing that means a whole afternoon of checking. It is safer to leave it alone."*

That is how things decay. People do not avoid improvement because they do not care. They avoid it because they are afraid of breaking something and finding out too late.

Now suppose the same check took a few seconds. The fear goes, and with it the excuse. People make small improvements every day, because they learn at once whether each one worked.

So testing is not a stage at the end that belongs to somebody else. How easily a thing can be checked is part of its design, and it decides whether the thing will still be improving in ten years.

---

## Put each check where it is cheapest

Think of a restaurant kitchen. The cook tastes the sauce while it is on the stove. The head chef looks at each plate before it leaves. Now and then, someone eats the whole meal at a table, as a customer would.

Each check catches something the others cannot. Nobody would serve every sauce to a customer to find out whether it needs salt, and nobody would judge the restaurant by the sauce alone.

Good checking in any kind of work has the same three levels:

```pyramid
Level 3: Real conditions | Few | The whole thing, used as it will be used. Before it matters | #534AB7
Level 2: A realistic rehearsal | Some | The parts working together. Before work is shared | #185FA5
Level 1: Quick checks | Most | One piece on its own. While you work | #0F6E56
```
[[CAPTION:Figure]] Three levels of checking. Find each problem at the lowest level that can show it.

**Level 1: quick checks, all day long.** These take seconds, need nobody's permission and look at one piece at a time. Most mistakes are small and ordinary, and this is where to find them. If people have to queue, book or ask before they can check their work, they will check less often.

**Level 2: a realistic rehearsal.** Pieces that are right on their own can still fail together. A form collects a date one way and the office that receives it reads it another way. A rehearsal with stand-ins for the real thing finds these gaps while they are still cheap to close, before one team's change becomes another team's bad morning.

**Level 3: real conditions, kept for what only they can show.** Some things cannot be rehearsed: cold hands, bad light, a power cut, a queue of impatient people. Real trials are slow and expensive, so do not waste them on mistakes that a quick check would have found.

The common failure is to turn this upside down. A team with few quick checks finds everything at the last level, where each problem costs the most and there is the least time to fix it.

---

## Go looking for trouble

Most trials follow the happy path. Everything is connected, everyone has read the instructions, and the weather is fine. Such a trial proves that success is possible. It says little about what happens on a bad day.

Use the expensive level to be deliberately unkind. Cut the power halfway through. Send the form with half the boxes empty. Give the instructions to somebody who has never seen them. Practise the fire drill when the usual warden is on holiday.

Then ask two questions. Did it fail safely? And did it tell us what went wrong? The second question is the subject of Chapter 12.

---

## Check the result, not the method

Some teams have plenty of checks and still dread change. Usually it is because their checks test *how* the work is done instead of *what* it achieves.

Suppose you want to know whether a hotel's check-in is good. One way is to confirm that the receptionist opened the blue folder, then stamped the form, then picked up the phone. The other is to ask whether the guest reached the right room, quickly, with a working key.

The first list breaks the day someone finds a better way to do it. The second still works, and tells you whether the better way really is better.

```compare
| Checks the method | Checks the result
What it asks | Were these steps followed? | Did the guest get the right room?
When someone improves the work | Fails, although nothing is wrong | Passes, if the result is still good
What people learn | Do not change anything | Improve it, and find out at once
```
[[CAPTION:Figure]] Two ways to check the same work. Only one of them leaves room to improve it.

There are exceptions. Where a step matters for its own sake, such as a safety lock or a legal signature, check the step. Everywhere else, write down what must be true at the end and leave people free to find a better route to it.

---

## Before you change something old

Older systems often have no checks at all, and nobody is sure what they are supposed to do. Do not start by changing them. First write down what they do today, including the odd parts, and turn that into a quick check. Someone may depend on the oddity.

Then make one small change and check again. Chapter 17 uses this method to repair an ageing product without stopping work on it.

---

## An engineering example

Any change to SignalCore, the railway monitor in Chapter 1, had to be tried on one of two laboratory rigs, with a wait of four hours. So people avoided changes.

Most of the code did not need a rig. Deciding when to raise an alarm is arithmetic, and arithmetic runs on any laptop. Once the team had separated the decisions from the parts that touch the electronics, they could feed in recorded readings and check every alarm in about two seconds.

The rigs did not go away. They were freed for what only they could do: cutting the power halfway through, and running in the cold.

---

## Where to start on Monday

1. Ask the team which part of the work they are most afraid to change.
2. Find out how long it takes to check a change to it, including the waiting.
3. Look at the last three problems that were found late. For each, ask which quicker check could have found it.
4. Build that one check, and make it easy enough that people use it without being told.

Repeat it next month. The measure of success is not how many checks you have. It is whether people have stopped being afraid.

For connected products and software, the [testing guideline](../../guidelines/testing-principles-and-strategy.md) shows how to put the three levels into practice, with tools and an example in code.
