---
title: Battery budgeting and power profiling
---

# Battery budgeting and power profiling

"How long will the battery last?" is one of the first questions about any wireless product, and often one of the last to be answered properly. By then the case is made and there's no room for a bigger battery.

You can get a useful answer in an afternoon, before there's any hardware. Then you measure, and keep correcting it.

```mermaid
flowchart LR
    A["Estimate<br/>on paper"] --> B["Choose<br/>the battery"]
    B --> C["Design the hardware<br/>and software to sleep"]
    C --> D["Measure<br/>real devices"]
    D -->|"Correct the estimate"| A
```

[[CAPTION:Figure]] The budget is never finished. Update it whenever you learn something.

## The sum

A device spends its life in a few states: asleep, measuring, sending. For each one you need two numbers: how much current it uses, and for how long each day.

**Charge used in a day = current × time, added up for every state.**

Take a sensor that measures every 5 minutes and sends 4 times a day:

| State | Current | Time in a day | Charge in a day |
| --- | --- | --- | --- |
| Asleep | 0.005 mA | 24 hours | 0.12 mAh |
| Measuring | 4 mA | 288 times, 0.03 s each | 0.01 mAh |
| Sending | 150 mA | 4 times, 8 s each | 1.33 mAh |
| **Total** | | | **1.46 mAh** |

[[CAPTION:Table]] An example budget. These numbers are made up, but they're typical.

```mermaid
pie showData
    title Charge used in a day (mAh)
    "Sending" : 1.33
    "Asleep" : 0.12
    "Measuring" : 0.01
```

[[CAPTION:Figure]] Now you know where to work. Making the measurement faster would change nothing.

**Life in days = charge you can really use ÷ charge used in a day.**

A battery marked 2,600 mAh won't give you all of that. Cold weather, age and the voltage your chips need all take a share. Suppose that you get 70%, which is 1,820 mAh:

- Sending 4 times a day: 1,820 ÷ 1.46 is about 1,250 days, or **3.4 years**.
- Sending once a day: the total falls to 0.46 mAh, and the battery lasts **more than 10 years**.

One question to the customer, "Do you need it four times a day?", did more than any engineering could.

## What the label doesn't tell you

- **Cold.** Many batteries give much less at -20 °C than at room temperature. Look at the curves in the datasheet.
- **Age.** A battery loses a little every year, even on a shelf. Over ten years it adds up.
- **Voltage.** When the voltage falls below what your chips need, the battery is finished for you, even if there's charge left in it.
- **Short, high currents.** When the radio starts, the voltage dips. If it dips too far, the device restarts, tries to send again, and restarts again. It can empty the battery in days.

The last one gets worse with cold and age. So it often appears in the second winter, and never in the lab.

## Choosing a battery

| Type | Voltage | Good at | Take care |
| --- | --- | --- | --- |
| **Lithium thionyl chloride** (Li-SOCl₂) | 3.6 V | Ten years or more, and very cold or hot places | Bad at short, high currents without help |
| **Lithium manganese dioxide** (Li-MnO₂) | 3.0 V | Higher currents, small sizes | Holds less |
| **Lithium iron phosphate** (LiFePO₄) | 3.2 V | Recharging, for example with solar | Don't charge it below freezing |
| **Alkaline** | 1.5 V | Cheap, and sold everywhere | Weak in the cold, and it can leak |

[[CAPTION:Table]] Common batteries for connected devices. The datasheet of your battery is what counts.

Think about more than electricity. Can people buy it? Can they change it without tools? What do the rules say about sending it by air?

### Batteries that go to sleep

Lithium thionyl chloride batteries last so long because a thin layer forms inside them that stops them losing charge. After months of rest, that layer also stops them giving a high current. The first time the radio starts, the voltage can fall far enough to restart the device.

The usual answer is a capacitor next to the battery. The battery fills it slowly, and it gives the short burst that the radio needs.

```mermaid
flowchart LR
    B["Battery<br/>lots of charge,<br/>slow to give it"] -->|"a little,<br/>all the time"| C["Capacitor<br/>little charge,<br/>fast to give it"]
    C -->|"a lot,<br/>for a moment"| R["Radio"]
```

[[CAPTION:Figure]] The battery stores the energy, and the capacitor delivers it.

Capacitors lose some charge too, so put that in the budget. If a device may have been in a warehouse for a year, let it draw a small current for a few seconds before the first time it sends. The battery's maker can tell you how much.

## Making it sleep

Most devices should be asleep more than 99% of the time. The software should wake up, do its job, and go back to sleep.

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Asleep
    Asleep --> Measuring: timer or event
    Measuring --> Asleep: nothing to send
    Measuring --> Sending: time to send
    Sending --> Asleep: done, or took too long
```

[[CAPTION:Figure]] Every path leads back to sleep, including the ones where something fails.

1. **Limit how long anything can take.** If the sensor doesn't answer or there's no signal, give up and sleep. A device that waits for ever is dead in a day or two.
2. **Wait longer after each failure.** With no signal, trying again every minute empties the battery.
3. **Turn off what you don't need.** A sensor chip that you forgot about can use more than the processor. If a part can't sleep well, let the software cut its power.
4. **Don't leave pins unconnected.** An input that floats can waste current. Set unused pins to a known state.
5. **Stop the regular tick.** Many small operating systems wake up a thousand times a second to look at the clock. Most have a "tickless" setting that doesn't.
6. **Send less often, and more at once.** Connecting usually costs more than the data.
7. **Be careful when you turn off voltage protection.** It saves a little current while asleep. But without it, a device can behave strangely as the battery dies.

## Measuring it

The estimate tells you what should happen. Measure to see what does.

You need an instrument that can see both microamps and hundreds of milliamps, and switch between them quickly. An ordinary meter can't: it misses the short bursts, and it may disturb the device. Power profilers and power analysers are made for this.

- **Measure whole days, not only one cycle.** Look for things that you didn't expect.
- **Measure with a bad signal.** The radio uses more power and takes longer. Do this in a shielded box, so that you can repeat it.
- **Measure hot and cold.** Sleep current often rises when it's hot, and batteries suffer when it's cold.
- **Measure several devices.** Parts differ.
- **Remove the debugger.** It often keeps the processor awake.

## Before each release

A software change can double the power use, and nobody will notice for a year. So check this every time:

| Check | Pass if |
| --- | --- |
| Current while asleep | No more than 10% above the budget |
| Charge used in a normal day | Within the budget |
| Lowest voltage when sending, in the cold, with an old battery | Still safely above the level where the device restarts |
| No signal for a day | Within the budget for a bad day |
| A sensor that doesn't answer | The device goes back to sleep in time |

[[CAPTION:Table]] A power check for each release. Use your own limits.

Do the first two automatically if you can, on the same bench as your other hardware tests.

## In the field

Have each device report its battery voltage, how often it sent, and how long it was awake. Compare that with the budget. You'll find the bad locations and the bad releases while there's still time to do something.

Voltage alone is a poor guide for lithium batteries. It stays almost level for years and then falls quickly. Counting the charge used is better.
