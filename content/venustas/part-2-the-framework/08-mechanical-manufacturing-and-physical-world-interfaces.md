---
title: "Chapter 8: The Physical World: Design for the People Who Make, Fit, and Repair It"
---

# Chapter 8: The Physical World: Design for the People Who Make, Fit, and Repair It

Somewhere in your home there is probably a thing that cannot be mended without taking apart something else. Perhaps it is a boiler with a cupboard built round it, or a car headlight that needs the bumper off.

Somebody designed that. They were not careless. They had simply never watched anyone change the bulb.

A design is not finished when it works once, on a desk, in the hands of the person who made it. It is finished when other people can make it in numbers, fit it in the place it is meant for, and put it right on a bad day. Those people are users too, and they are easy to forget.

---

## Go to where it will live

Every place has facts that nobody writes in a specification. The floor is wet. The door opens the wrong way. The sun is on the screen from three o'clock. The person doing the job is wearing gloves, or is holding a child.

You will not learn these by asking for requirements, because the people who know them have stopped noticing. Go and look. Better still, do the job yourself once, at the time of day when it is normally done.

Then try the design there while it is still cheap to change. A trial in the real place, with a rough version, teaches more than a polished version in an office.

---

## Make the wrong way impossible

If something can be put together the wrong way round, sooner or later it will be. The usual response is a warning label or a reminder to take care. Both ask a tired person to be perfect.

A British plug takes a better approach. It has three pins in a triangle, and it goes into the socket one way only. Nobody needs training and nobody needs to concentrate.

Japanese manufacturing calls this *poka-yoke*, or mistake-proofing. The idea works far beyond factories:

- A form that will not accept a return date before the departure date.
- Two hoses with different fittings, because they carry different things.
- A checklist that lives on the machine, not in a drawer.

```mermaid
flowchart LR
    W["Warn people<br>'Please take care'"] --> S["Show them<br>Colours, labels, shapes"] --> P["Make it impossible<br>It only fits one way"]
    style W fill:#FCEBEB,stroke:#A32D2D,color:#791F1F
    style S fill:#FAEEDA,stroke:#854F0B,color:#633806
    style P fill:#E1F5EE,stroke:#0F6E56,color:#085041
```
[[CAPTION:Figure]] Three ways to prevent a mistake. Move as far to the right as you can afford.

---

## Making one is not making many

An expert can make almost anything once. They adjust as they go, and they know which part needs a gentle push. The hundredth person to make it does not know that.

So invite the people who will do the work in quantity to look at the design early, and ask them three things:

- Which step would you get wrong at the end of a long shift?
- Which step would you be waiting for?
- How would you know, before it leaves you, that this one is good?

The last question matters most. If there is no quick way to tell a good one from a bad one, the customer will do it for you.

---

## Design for the bad day

Things wear out and break. When they do, somebody has to work out what is wrong, get to it, replace it, and be sure that it is fixed. Each of those steps can be easy or miserable, and the difference is decided at the drawing board.

```compare
| Designed to be sold | Designed to be mended
Finding the fault | Open it and guess | It shows which part has failed
Reaching the part | Remove three other things | The parts that wear are at the front
Replacing it | Loose screws and special tools | Fixings that stay put, ordinary tools
Knowing it worked | Wait and see | A clear sign, there and then
```
[[CAPTION:Figure]] The same repair, designed for or not.

Services need this as well. Ask how a customer puts right a wrong address, or how a new colleague undoes a mistake in the booking system. If the answer is "phone Janet", the repair has not been designed.

---

## An engineering example

A team designs a small wireless sensor for pumps. Its aerial works well in the office, where the sensor sits on a wooden desk. Then the first units are bolted to iron pump housings, and many go silent. Metal close to an aerial changes how it behaves, so the design that passed every test was tuned for a desk.

The remedy was simple but late: test on a pump from the start, and keep a gap between the aerial and the metal. Nobody had lacked the skill. They had tested the product somewhere it would never be used.

---

## Where to start on Monday

1. Find the person who makes, fits or mends your work. Ask to watch for an hour, and say little.
2. Write down every point at which they pause, improvise or swear.
3. Choose the most common one, and change the design so that it cannot happen.
4. Invite that person to look at the next design before it is finished.

Chapter 9 looks at what happens when a design succeeds, and everybody wants it slightly different.

For heat, sealing, radio, vibration and factory testing, see the [interfaces and co-design guideline](../../guidelines/interfaces-and-co-design.md).
