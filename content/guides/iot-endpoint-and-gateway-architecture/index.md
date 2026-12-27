---
title: IoT endpoint and edge gateway architecture
---

# IoT endpoint and edge gateway architecture

When you pack for a week's camping, every item has to earn its place. You can't pop back for a bigger torch or a spare battery. When you furnish a house, there is always room for one more thing, and there's a socket on the wall.

Connected devices divide in much the same way. A small sensor in a field is camping: it has one battery, very little memory and nobody nearby to help. A **gateway**, the box that collects from many sensors and passes their readings on, is more like a house.

This guide helps you choose the parts of such a system and make them work together. It is for anyone who designs, buys or runs connected products. You don't need to be an electronics engineer.

## The example

The [Cyber security guide](../cybersecurity/index.md) uses a park watering controller. This guide looks at the rest of the same invented park:

- **60 soil sensors**, buried in the flower beds. Each runs on a battery and sends a few numbers.
- **One gateway**, in the gardeners' hut. It has mains power and a mobile connection.
- **One water pump**, in the same hut, with a sensor that listens for wear.

```mermaid
flowchart LR
    S["60 soil sensors<br/>Battery"] -->|"Short messages by radio"| G["Gateway<br/>Mains power"]
    P["Pump sensor<br/>Mains power"] -->|Cable| G
    G <-->|"Mobile network"| W["Web service"]
```

[[CAPTION:Figure]] The parts of the park system. Each has a different job and different limits.

## The five decisions

These decisions affect each other. If you send readings more often, you need a bigger battery. If you store more, you need more memory. Expect to go round more than once.

| Chapter | Question it answers |
| --- | --- |
| [Devices and hardware](01-device-tiers-and-hardware-architecture.md) | How capable does each device need to be? |
| [Connections](02-connectivity-and-protocol-tradeoffs.md) | How will the devices talk to each other and to us? |
| [Power](03-power-architecture-and-duty-cycling.md) | How long will it run, and what uses the energy? |
| [Storage](04-edge-storage-and-local-resilience.md) | What happens when the power or the connection fails? |
| [Where to do the work](05-edge-intelligence-and-processing.md) | What should be worked out on the device, and what should be sent on? |

[[CAPTION:Table]] What each chapter helps you decide.

## Three ideas to keep in mind

1. **Start with the job, not the chip.** Write down what the device must do, how often, and for how many years. Then look at parts.
1. **Expect things to fail.** Batteries fade, signals drop and power goes off halfway through. Decide what should happen next, before it happens.
1. **Try it in the real place.** A radio that works across an office may not work under a metre of wet soil.

## If you only have an hour

Read the power chapter, even if your device plugs in. Working out where the energy goes makes you ask what the device is really doing, and how often it needs to.
