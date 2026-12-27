---
title: MISRA C
---

# MISRA C

C lets you do almost anything, including many things that you didn't mean to do. MISRA C is a list of rules for staying away from the dangerous parts.

It came from the car industry in the 1990s, when software started to control things that could hurt people. Now it's used in medical equipment, aircraft, factories and energy meters: anywhere that a fault is serious.

## What it's really about

MISRA isn't about style. It doesn't care where you put your brackets. Nearly every rule is there because some piece of C can go wrong in a way that's hard to see:

| Problem | For example |
| --- | --- |
| The language doesn't say what happens | Reading a variable that was never set |
| Different compilers do different things | How big an `int` is |
| C changes types without telling you | Comparing a negative number with an unsigned one |
| It's legal, but probably not what you meant | `if (a = b)` |
| You can't prove that it always works | Recursion, or asking for memory while running |

[[CAPTION:Table]] The kinds of problem that MISRA rules prevent.

There are three kinds of rule:

- **Mandatory:** you must follow it, always.
- **Required:** follow it, or write down why you couldn't. That's called a deviation.
- **Advisory:** follow it if it's reasonable.

You need to buy the document to read the rules themselves. It's worth it, because each one has a reason and examples.

## Fix the cause, not the warning

A tool checks your code and gives you warnings. It's tempting to make each one go away as quickly as possible. That's how you get code that passes and is still wrong.

```c
uint32_t reading = SENSOR_ReadRaw();
uint16_t value = (uint16_t) reading;   /* The tool is happy now. */
```

If `reading` is 70,000, then `value` is 4,464, and nobody will ever know. The warning was right. The question was: what should happen when the number doesn't fit?

```c
uint32_t reading = SENSOR_ReadRaw();
uint16_t value = 0U;

if (reading > UINT16_MAX)
{
    value = UINT16_MAX;
    hasSensorFault = true;
}
else
{
    value = (uint16_t) reading;
}
```

Now the cast is safe, and a reader can see why. It may be better still to change `SENSOR_ReadRaw()`, so that it returns the right type.

## Three kinds of warning

```mermaid
flowchart LR
    A["A warning"] --> B{"Can it<br/>go wrong?"}
    B -->|Yes| C["Fix the bug"]
    B -->|"No, but the code<br/>makes it hard to tell"| D["Fix the design"]
    B -->|"No, and there's<br/>no better way"| E["Write down why"]
```

[[CAPTION:Figure]] What to do with a warning.

If you see the same warning in fifty places, don't fix it fifty times. Something that they all use has the wrong type or the wrong shape. Change that, and most of them go away.

## When you have to break a rule

Sometimes you do. To use the hardware, for example, you have to turn a number into an address, and there's a rule about that. This is fine, as long as you say so.

A good explanation says which rule, why, and why it's still safe:

```c
/* MISRA C Rule 11.4: turns a number into a pointer.
 * Why: the timer's control register is at a fixed address.
 * Safe because: the address is from the reference manual, it is
 * aligned, and only this file uses it. */
#define TIMER_CTRL (*(volatile uint32_t *) 0x40000000U)
```

A bad one says `/* ignore MISRA */`. That tells the next person nothing.

- **Keep them few and in one place.** Put the code that touches hardware in a small number of files.
- **Turn off one rule for one line,** never for a whole project.
- **Have somebody else agree.** Keep a list, and look at it now and then.

## Habits that help

Code like this rarely gets warnings:

- Use types with a known size, such as `uint16_t`.
- Give every variable a value when you make it.
- Don't mix signed and unsigned numbers.
- Decide on memory when you build, not while running.
- Write a function where you were going to write a clever macro.
- Keep functions short, with one job each.
- Check what functions return.

The [C coding standard](c-coding-standard.md) turns these into rules for everyday work.

## Making it part of the work

1. **Choose your rules and your tool at the start.** On an old project, begin with the mandatory rules, and add more over time.
2. **Check on your own computer,** before anybody reviews the code.
3. **Check again on the build server,** and don't merge anything that adds a new warning.
4. **Save the reports.** If you need to show an inspector that you did this, they're the evidence.

On old code, the first run can give thousands of warnings. Don't try to fix them all: changing code that works can break it. Stop new ones first. Then fix the serious ones, and clean up the rest when you're changing that file anyway.

## Questions for a review

- What could go wrong here, and does this change stop it?
- Why is this cast needed? Is the type wrong somewhere else?
- Would the explanation make sense to somebody who joins next year?

## What it doesn't do

MISRA won't tell you whether the code does the right thing. It says little about whether the design is good, or whether it's fast enough. Tools can't find everything either, especially problems with timing. You still need reviews and tests.

## Further reading

- *MISRA C:2012 Guidelines* (official), and the later editions from [MISRA](https://misra.org.uk/)
- *Beyond MISRA: Designing Safe C Interfaces* (Barr Group webinars)
- *Effective C* by Robert Seacord
- *Best Kept Secrets of Peer Code Review* by SmartBear
- *Clean Code* by Robert Martin (concepts only)
- *Code Complete* by Steve McConnell
- ISO 26262-6: software for road vehicles
- IEC 61508-3: software for safety systems
- CERT C Secure Coding Standard
