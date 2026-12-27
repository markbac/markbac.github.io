---
title: Hardware-in-the-loop and automated testing
---

# Hardware-in-the-loop and automated testing

Before a play opens, the actors read their lines at a table. Then they walk through it in a rehearsal room. Later they try it on the real stage, with the lights and the costumes. Nobody hires the theatre to find out whether someone knows their lines.

Testing a connected product works the same way. Start where mistakes are cheap to find, and move towards the real thing. This guide covers each stage, from checks that take a second on a laptop to a bench that cuts the power to a real device all night.

It is for anyone who builds or pays for connected products. There are a few short pieces of code, and you can skip them without losing the thread.

## The example

The guide uses the same invented product as the [Cyber security guide](../cybersecurity/index.md): a **park watering controller**. It is a box on a post that opens a valve, waters the flower beds and reports to a web service.

A lot can go wrong. The valve could stick, the battery could fade, the signal could vanish and the software could simply be mistaken. No single kind of test will find all of that.

```mermaid
flowchart LR
    A["Laptop<br/>Is the thinking right?"] --> B["Pretend device<br/>Do the parts<br/>work together?"]
    B --> C["Test bench<br/>Does it work on<br/>the real thing?"]
    C --> D["Real parks<br/>Does it work in<br/>real life?"]
```

[[CAPTION:Figure]] Each stage is slower, dearer and closer to real life than the last.

## What each chapter covers

| Chapter | Question it answers |
| --- | --- |
| [Choosing what to test where](01-the-iot-testing-pyramid.md) | How much of each kind of test do we need? |
| [Testing on a laptop](02-host-based-firmware-testing.md) | How can we test the software without the device? |
| [Testing on a pretend device](03-qemu-virtual-hardware-simulation.md) | What can a simulated device tell us? |
| [Building a test bench](04-hil-bench-design-and-automation.md) | How do we test real devices without a person pressing buttons? |
| [Making things go wrong](05-network-simulation-and-chaos-testing.md) | How will it behave on its worst day? |

[[CAPTION:Table]] The chapters of this guide.

## Three ideas to keep in mind

1. **A test should be able to fail.** If a test has never failed, break something on purpose and check that it notices.
1. **Test what would hurt.** A valve that won't close matters more than a light that blinks slowly.
1. **People stop listening to a test that cries wolf.** If it fails for no reason, repair it or remove it.

## If you only have an hour

Read the last chapter, then unplug your device while it's busy. Do it ten times. You may learn more than you did last month.
