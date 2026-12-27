---
title: QEMU and virtual hardware simulation
---

# QEMU and virtual hardware simulation

Pilots train in a simulator. It isn't an aeroplane, but the controls are right and the engine can fail as often as the instructor likes. Nobody gets hurt, and several people can train at once.

You can do the same with a device. A **simulator** is a program that pretends to be the chip. You give it the same software that you would put on the box, and it runs it on an ordinary computer.

## What it adds to laptop tests

On a laptop, you test the rules by themselves. A simulator runs the whole thing: the rules, the operating system and the parts that talk to the electronics.

That lets you find faults that only appear when everything runs together:

- The box starts up in the wrong order.
- Two jobs each wait for the other, and both wait for ever.
- A message arrives in the middle of saving a setting.
- One part of the software runs out of its share of memory.

## Two common tools

| | QEMU | Renode |
| --- | --- | --- |
| **Good at** | Running the software quickly | Copying a whole board, and several boards talking to each other |
| **Pretend sensors and parts** | A few | Many, and you can add your own |
| **Setting up** | Quick, if your kind of chip is supported | Takes longer, because you describe your board |
| **Choose it when** | You want to check that the software starts and its jobs work together | You need sensors, memory chips or a pretend radio |

[[CAPTION:Table]] Two free simulators. Some teams use both.

Neither copies the exact timing of a real chip. If a fault depends on a millionth of a second, you need the bench.

With QEMU, one line can start the software on a pretend board:

```bash
qemu-system-arm -M mps2-an386 -nographic -semihosting -kernel build/firmware.elf
```

The board in this example has an Arm Cortex-M4, a common kind of small processor. The software can print messages to your screen, and tell the computer whether the tests passed.

## A test that tells a story

Good simulator tests read like a short story about the product. For the watering box:

```mermaid
sequenceDiagram
    participant T as Test
    participant B as Pretend box
    T->>B: Start up
    B->>T: Ready
    T->>B: The soil is dry, and it's six o'clock
    B->>T: Valve open
    T->>B: The soil sensor has stopped answering
    B->>T: Valve closed. Sensor fault reported
```

[[CAPTION:Figure]] The test changes the pretend world, and checks what the box does about it.

Write the story first, in plain words, with someone who knows the product. Then turn it into a test. A gardener can tell you that a dry bed at noon should wait until evening. The code can't.

## Why it's worth having

- **You can start early.** The real board may be months away. The software doesn't have to wait for it.
- **It's always available.** Everyone can have a pretend box, and nobody can break it.
- **Many can run together.** Twenty tests can run on twenty pretend boxes at once.
- **It does the same thing every time.** When a test fails, you can run it again and watch.
- **It fails on request.** You can stop a sensor at exactly the wrong moment, as often as you like.

## When it isn't worth it

A simulator is one more thing to look after. If your chip isn't supported, someone has to describe it, and keep that description correct.

Try the smallest useful step first: does the software start, and does it say that it's ready? If that takes a day to set up, carry on. If it takes a month, the time may be better spent on the bench.

Small, simple products may not need this layer at all. Good laptop tests and a modest bench can be enough.

## Don't trust it too much

A simulator behaves as the manual says it should. Real chips have faults that aren't in the manual, or are listed in a separate document that nobody read. A pretend battery never sags, and a pretend radio has no hedge in front of it.

So when the simulator and the real box disagree, believe the box. Then find out why, and correct the simulator if you can.

## Before you move on

- [ ] The software that we test is the same software that we ship, or very nearly.
- [ ] The first test checks that it starts and says that it's ready.
- [ ] Our stories were written with someone who knows the product.
- [ ] We make parts fail at awkward moments.
- [ ] The tests run by themselves on every change.
- [ ] We know what the simulator can't tell us, and we test that on the bench.
