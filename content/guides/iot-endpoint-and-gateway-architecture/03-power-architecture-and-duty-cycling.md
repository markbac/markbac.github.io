---
title: Power architecture and duty cycling
---

# Power architecture and duty cycling

If your household budget doesn't add up, the answer is rarely one big purchase. It may be a small payment that goes out every day, or one that you'd forgotten. Energy in a battery-powered device goes the same way.

So make a budget. List everything that uses energy, how much and how often. It takes an hour, and it often changes the design.

## Where will the power come from?

| Source | Advantage | Drawback | Good for |
| --- | --- | --- | --- |
| **Battery you replace** | Works anywhere | Someone has to visit | Sensors that send very little |
| **Rechargeable battery and solar panel** | Can run for years | Dark winters, dirt and shade | Outdoor devices that need more energy |
| **Mains** | Plenty of power | Needs a socket, and safety approval | Gateways, pumps, screens |
| **Power over a network cable** | One cable for power and data | Needs suitable network equipment | Cameras, door controls, indoor gateways |

[[CAPTION:Table]] Common sources of power.

Mains power fails too. Decide whether the device should carry on, shut down tidily or simply stop. The gateway in the park has a small battery that lasts long enough to send one message: "The power has gone off."

## Make an energy budget

A battery's size is given in milliamp-hours (mAh). It tells you how much current it can supply, and for how long. A 2,000 mAh battery could supply 2 milliamps for 1,000 hours, at least on paper.

Here is a budget for one soil sensor. It sleeps nearly all the time, takes a reading every 15 minutes and sends its readings once an hour.

| What it does | Current | How long each time | Times a day | Energy a day |
| --- | --- | --- | --- | --- |
| Sleeps | 0.005 mA | All day | | 0.12 mAh |
| Takes a reading | 8 mA | 0.5 seconds | 96 | 0.11 mAh |
| Sends readings | 40 mA | 3 seconds | 24 | 0.80 mAh |
| **Total** | | | | **1.03 mAh** |

[[CAPTION:Table]] An energy budget for a soil sensor. The figures are invented, but the method is real.

To work out a line, multiply the current by the number of hours it flows each day. Sending takes 24 × 3 = 72 seconds, or 0.02 hours. Then 40 × 0.02 = 0.8 mAh.

If the battery can really supply 2,000 mAh, it should last about 1,950 days, or a little over 5 years.

### Now change something

The budget shows where to look. Sending uses about three-quarters of the energy, so making the chip sleep more deeply would hardly help. Sending less often would.

```mermaid
xychart-beta
    title "Estimated battery life in years"
    x-axis ["Every 15 minutes", "Every hour", "4 times a day"]
    y-axis "Years" 0 --> 16
    bar [1.6, 5.3, 15.2]
```

[[CAPTION:Figure]] The same sensor and battery, sending at three different rates.

Don't promise the 15 years. Batteries lose charge as they age, and over that time something else will probably fail first. What the chart does tell you is that sending every 15 minutes would be a mistake, unless somebody really needs it.

So ask them. "How soon do you need to know that the soil is dry?" is a question about gardening, and it decides the size of the battery.

## Keep the device asleep

A device that lasts for years does almost nothing, almost all the time. It wakes, does its job quickly and goes back to sleep.

```mermaid
flowchart LR
    A["Asleep"] -->|"Timer"| B["Take a reading"]
    B --> C{"Time to send,<br/>or something urgent?"}
    C -->|No| A
    C -->|Yes| D["Send, then listen<br/>for a reply"]
    D --> A
```

[[CAPTION:Figure]] The daily life of a battery-powered sensor.

Things that keep it awake, or make its sleep expensive, are easy to miss:

- **A light.** Even a small one can use far more than the sleeping chip.
- **A sensor left switched on.** Turn off its power between readings.
- **A part that wastes a little all day.** Some power supply parts use more by themselves than the sleeping device does. Check the figure for "no load".
- **A radio that keeps trying.** With no signal, a device can search until its battery is flat. Make it wait longer after each failure.
- **A timer that ticks when nothing is happening.** Many operating systems for small devices have a setting that turns this off during sleep.

## When the power is nearly gone

Sending needs a short burst of power. An old or cold battery may not manage it. The voltage drops, the chip restarts, tries to send again and drops once more. A battery with plenty of energy left can look completely dead.

Plan for it:

1. **Add a small reserve.** A capacitor stores enough energy for the burst and refills slowly from the battery.
1. **Watch the voltage while sending.** The figure at rest looks healthy for too long.
1. **Do less when it's low.** Send once a day rather than hourly, and say why.
1. **Stop safely.** Below a set level, save what matters and shut down. Don't start an update.
1. **Test it cold.** Put the device in a freezer, and see how well it sends.

Most chips can also hold themselves in reset when the voltage is too low to run properly. Make sure that this is turned on. A chip that half works is worse than one that has stopped.

## Measure the real thing

A budget is a prediction. Now check it. Connect a meter that can follow both a tiny sleeping current and a sudden burst, because an ordinary one will miss one or the other. Record a whole day, including a failed connection.

If the real figure is higher than the budget, something is awake that shouldn't be. Finding it on your bench is much cheaper than changing 60 batteries.

The [battery budgeting standard](../../standards/iot-battery-budgeting.md) covers battery types and measuring in more depth.

## Before you build

- [ ] We have an energy budget, and it says what uses the most.
- [ ] We have asked how often people really need the readings.
- [ ] We have measured a whole day on a real device.
- [ ] The device still sends when it is cold and its battery is old.
- [ ] A device with no signal doesn't flatten its own battery.
- [ ] We will know that a battery is running low in time to replace it.
