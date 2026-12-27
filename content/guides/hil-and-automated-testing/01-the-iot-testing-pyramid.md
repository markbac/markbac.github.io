---
title: The IoT testing pyramid
---

# The IoT testing pyramid

When you cook a big meal, you taste the sauce as you go. You don't wait until the guests are seated to find out that you used sugar instead of salt. But tasting the sauce won't tell you whether the table is big enough. You need different checks at different times.

The idea of a **testing pyramid** is to have many quick, cheap checks at the bottom and a few slow, realistic ones at the top.

## Four layers

```mermaid
flowchart TB
    D["Real places<br/>A few devices, for weeks"]
    C["Test bench<br/>Some tests, on real devices"]
    B["Pretend device<br/>More tests, on a computer"]
    A["Laptop<br/>Most tests, in seconds"]
    D --- C --- B --- A
```

[[CAPTION:Figure]] The four layers. The lower ones are quicker, and there are more of them.

Each layer finds problems that the others miss:

| Layer | It finds | It misses |
| --- | --- | --- |
| **Laptop** | Mistakes in thinking, such as watering for 50 minutes instead of 5 | Anything to do with the real device |
| **Pretend device** | Parts of the software getting in each other's way | Electrical faults, exact timing, real radio |
| **Test bench** | Too much power used, parts that freeze, faults in the wiring | Mud, frost, spiders and people |
| **Real places** | The things that nobody imagined | Rare faults, unless you wait a long time |

[[CAPTION:Table]] Every layer has a blind spot, so you need more than one.

## Why most tests belong at the bottom

A fault costs more the later you find it, because more people are involved. Take a mistake in the watering time:

- **On a laptop,** one person sees it in seconds and fixes it before lunch.
- **On the test bench,** it fails overnight. Someone has to work out whether the fault is in the software, the box or the bench.
- **In a real park,** the flower bed floods. The council rings, someone drives out, and an update goes to every box.

It's the same mistake each time. Only the bill changes.

That doesn't mean that you should skip the top layers. A box that passes every laptop test can still flatten its battery in a week, because a laptop has no battery to flatten.

## How many of each?

You may see exact figures quoted, such as 70% in the bottom layer. Treat them as a rough shape, not a rule. A product that is mostly calculation needs more laptop tests. A product that is mostly motors and sensors needs more time on the bench.

For each thing that could go wrong, ask two questions:

```mermaid
flowchart LR
    A{"How bad<br/>would it be?"} -->|"Serious"| B{"What is the lowest layer<br/>that could find it?"}
    A -->|"Just annoying"| C["One quick test,<br/>or none"]
    B --> D["Put the main tests there"]
    D --> E["Add one or two<br/>higher up, to be sure"]
```

[[CAPTION:Figure]] Decide by what could go wrong, not by a target number.

Here is how that works for the watering box:

| What could go wrong | Main tests | Check again |
| --- | --- | --- |
| The valve stays open too long | Laptop | Bench, with a real valve |
| It crashes when a message arrives during watering | Pretend device | Bench |
| The battery runs down too quickly | Bench | Real park, for a month |
| It loses its settings in a power cut | Bench | |
| Nobody can hear it through a hedge | Real park | |

[[CAPTION:Table]] Matching each worry to a layer.

## When to run them

- **While someone is writing code:** the laptop tests, every few minutes.
- **When a change is ready to share:** the laptop tests and the pretend device.
- **Every night:** the bench, with the long tests.
- **Before a release:** everything, and then a few real places before the rest. The [fleet guide](../iot-fleet-operations/04-fleet-scale-ota-campaigns.md) explains how to widen a release safely.

If the quick tests take more than a few minutes, people stop running them. Keep them quick, and move the slow ones up a layer.

## How do you know it's working?

Look at the faults that customers find. For each one, ask which layer should have caught it, and add a test there. Over time, your tests grow around the places where your product really fails.

The number of tests tells you very little. A hundred tests of the easy parts are worth less than one good test of the valve.

The [testing strategies primer](../../primers/testing-strategies.md) covers other kinds of test.

## Before you move on

- [ ] We have listed what could go wrong, with the worst first.
- [ ] Each serious problem has a test in the lowest layer that could find it.
- [ ] Each serious problem is checked once more, closer to real life.
- [ ] The quick tests finish in a few minutes.
- [ ] When a customer finds a fault, we add a test for it.
