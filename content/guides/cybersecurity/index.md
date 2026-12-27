---
title: Cyber security and threat modelling for connected systems
---

# Cyber security and threat modelling for connected systems

You lock your front door, but you probably don't have a bank vault in the hall. You chose a lock that suits what you own, where you live and who might try the handle. Securing a connected device works the same way. You decide what matters, work out what could go wrong, and spend your effort there.

Connected devices need extra thought for three reasons. They sit where strangers can touch them. They are expected to run for years. And one weakness is often repeated in every device you have sold.

This guide explains how to make those choices. It is for anyone who designs, builds or runs connected products, and you don't need to be a security specialist to use it.

## The example

The chapters share one invented product: a **park watering controller**. It is a small box on a post in a public park. It opens water valves, measures soil moisture, and reports to a web service over the mobile network. The council owns 400 of them.

It is an ordinary product, but there is plenty to go wrong. Someone could flood a flower bed, run up a water bill, or use one box to reach the other 399.

## How the chapters fit together

```mermaid
flowchart LR
    A["1. Decide what<br/>could go wrong"] --> B["2. Protect<br/>the device"]
    A --> C["3. Protect<br/>the connection"]
    A --> D["4. Keep it<br/>up to date"]
    B --> E["5. Show that you<br/>meet the rules"]
    C --> E
    D --> E
```

[[CAPTION:Figure]] Threat modelling comes first because it tells you how much of the rest you need.

Each chapter answers one question.

| Chapter | Question it answers |
| --- | --- |
| [Threat modelling](01-threat-modeling-foundations.md) | What could go wrong, and which problems matter most? |
| [Hardware security](02-hardware-and-silicon-security.md) | What if somebody has the device in their hands? |
| [Network security](03-transport-and-network-security.md) | How do the device and the service know they can trust each other? |
| [Secure updates](04-secure-firmware-updates-ota.md) | How do we fix a weakness without creating a new one? |
| [Standards and the law](05-standards-and-compliance.md) | What must we do, and how do we show that we did it? |

[[CAPTION:Table]] What each chapter helps you decide.

## Four ideas to keep in mind

1. **Expect one device to be broken into.** Design so that it gives the attacker nothing that works on the others.
1. **Don't rely on one defence.** If the network protection fails, the device should still refuse a bad update.
1. **Make the safe way the normal way.** If security depends on someone remembering a step, one day they will forget it.
1. **Plan to change it.** Keys expire, methods weaken and faults come to light. A device that can't be updated can't stay secure.

## If you only have an hour

Read the first chapter and draw your own system with the people who build it. You will usually find at least one surprise, and you will know which of the other chapters to read next.
