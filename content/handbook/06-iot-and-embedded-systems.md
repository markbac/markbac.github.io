---
title: IoT and embedded systems
---

# IoT and embedded systems

If a website goes wrong, you fix it and people refresh the page. If the sensor in the greenhouse goes wrong, it is screwed to a post, forty miles away, behind a water butt. Its battery has to last for years. It has less memory than one photo needs, and nobody will ever press a reset button.

That changes how you design. This chapter covers what the device runs, how its software shares time, how it talks, and how it protects itself.

## What should it run?

| Kind of device | Memory | Runs | Suits | In our example |
| :--- | :--- | :--- | :--- | :--- |
| **Microcontroller** | Kilobytes | One simple program, or a small real-time system | Batteries, exact timing, low cost | The sensor |
| **Larger microcontroller** | Megabytes | A real-time system such as Zephyr or FreeRTOS | Screens, Wi-Fi, small gateways | A thermostat |
| **Small computer** | Gigabytes | Embedded Linux | Video, storage, many programs at once | The gateway |

[[CAPTION:Table]] Three sizes of device.

Choose the smallest that does the job **and leaves room for updates**. You will be adding security fixes for years. A chip that is 95% full on the first day is already too small.

```mermaid
flowchart LR
    S["Sensor<br>Sleeps nearly all the time"] <-->|"Low-power radio"| G["Gateway<br>Always on, stores readings"]
    G <-->|"Broadband"| C["Cloud service"]
    S -.->|"Or directly, over<br>the mobile network"| C
```
[[CAPTION:Figure]] Two ways home for a reading.

### Count the battery

In a battery device, power decides almost everything. The sensor should be asleep nearly all the time. The radio usually costs the most, so send less often, send less data, and don't listen for longer than you need. The standard for [battery budgets](../standards/iot-battery-budgeting.md) shows how to work it out before you build anything.

## Doing several things at once

A small device has one worker and several jobs: measure the temperature, listen to the radio, blink a light. A **real-time operating system** (RTOS) shares the time out. Each job is a task with a priority, and the most urgent task that is ready runs next.

"Real-time" doesn't mean fast. It means **on time, every time**.

```mermaid
flowchart LR
    H["Interrupt<br>'A reading is ready'"] -->|"queue"| T1["High priority<br>Read it"]
    T1 -->|"queue"| T2["Medium priority<br>Send it"]
    T3["Low priority<br>Blink the light"]
```
[[CAPTION:Figure]] Short interruptions, and queues between the jobs.

Three rules prevent most of the painful faults. They are painful because they appear once a month, and never on your desk.

**1. Ask for all the memory at the start.** A program that keeps borrowing and returning memory slowly breaks it into small pieces. After some months, there is no piece large enough, and it stops. Reserve everything when the device starts, or when you build it.

**2. Keep interrupts short.** An interrupt stops everything else. Note what happened, put it in a queue, and leave. Let an ordinary task do the work.

**3. Beware of the job that blocks a more urgent one.** Suppose that a slow, unimportant task holds the only key to the radio. The urgent task needs it and has to wait. Then a middling task starts, and pushes the slow one aside. Now the urgent task is waiting for a task that has nothing to do with it. This is **priority inversion**. The cure is a lock with **priority inheritance**: whoever holds the key is hurried along until they return it. In 1997, this fault kept resetting NASA's Mars Pathfinder, and engineers fixed it from Earth.

A **watchdog** is the last line of defence. It is a timer that restarts the device unless the software regularly says "I'm fine". See the primers on [real-time systems](../primers/rtos-and-freertos.md) and [watchdogs](../primers/watchdog-timers.md).

## How it talks

| Protocol | In plain words | Good for |
| :--- | :--- | :--- |
| **MQTT** | Publish and subscribe, over a connection that stays open | Gateways, and devices that send often |
| **CoAP** | Small questions and answers, with no lasting connection | Devices that sleep, and weak networks |
| **LwM2M** | CoAP plus a standard way to manage devices | Many devices that must be set up, watched and updated |
| **HTTP** | The language of the web. Heavier | Gateways and anything with mains power |

[[CAPTION:Table]] Four ways to send a reading.

You will need more than readings. Somebody has to change settings, see the battery level and send updates. **Lightweight M2M** (LwM2M) gives each of these a standard number, so different makers' devices can be managed in the same way.

```mermaid
flowchart LR
    P["/3303/0/5700"] --> A["3303<br>A temperature sensor"]
    P --> B["0<br>The first one"]
    P --> C["5700<br>Its present value"]
```
[[CAPTION:Figure]] An address in LwM2M: which kind, which one, which value.

See the primers on [MQTT](../primers/mqtt.md), [CoAP](../primers/coap.md) and [LwM2M](../primers/lwm2m.md), and the standard for [designing LwM2M objects](../standards/lwm2m-objects.md).

## A device that strangers can touch

Your server is in a locked room. Your sensor is on a post. Someone can take it home and open it, so assume that they will.

**Give each device its own identity.** Every sensor gets its own key, made for it alone. If one is broken open, the thief has one sensor, and not all of them. Keep the key in a part of the chip that won't give it up, or in a separate security chip.

**Check the software before running it.** This is **secure boot**. The first code to run is built into the chip and can't be changed. It checks the signature on the next piece, which checks the next. If a check fails, the device doesn't run it.

```mermaid
flowchart LR
    R["Built into the chip<br>Can't be changed"] -->|"checks"| B["Bootloader"]
    B -->|"checks"| A["Your program"]
    A -->|"runs only if<br>both were genuine"| OK["Working device"]
```
[[CAPTION:Figure]] Each piece vouches for the next.

**Update it safely.** An update that fails halfway must not leave a dead sensor on a post. Keep room for two copies of the program:

```mermaid
stateDiagram-v2
    direction TB
    [*] --> Old
    Old --> Loading: download into the spare space
    Loading --> Trying: signature is good
    Loading --> Old: signature is bad
    Trying --> New: it starts and passes its own test
    Trying --> Old: it fails, so go back
    New --> [*]
```
[[CAPTION:Figure]] There is always a working copy to go back to.

Send an update to a few devices first, wait, and then send it to the rest. Also stop anyone from loading an old version that has known faults. See the primers on [bootloaders](../primers/bootloaders.md) and [updates over the air](../primers/firmware-over-the-air.md).

## In short

- Power, memory and distance decide the design. Work them out first.
- Reserve memory early, keep interrupts short, and have a watchdog.
- Give every device its own identity, and always leave a way back from an update.

[Chapter 7](07-security-and-standards.md) covers security for the whole system, and what the law asks for.
