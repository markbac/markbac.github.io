---
title: Device tiers and hardware architecture
---

# Device tiers and hardware architecture

You wouldn't hire a lorry to post a letter. You also wouldn't send a cyclist to move a piano. Choosing the electronics for a device is the same sort of question: how much does it have to carry?

If you choose too little, you can't add a security fix three years from now. If you choose too much, you pay for it in every unit, and often in battery life too.

## Two very different kinds of computer

Most connected devices use one of two kinds.

| | Microcontroller | Small Linux computer |
| --- | --- | --- |
| **Think of** | A washing machine's controls | A very small laptop |
| **Starts in** | Less than a second | Several seconds or more |
| **Runs on** | A small battery, sometimes for years | Mains, or a large battery |
| **Runs** | One set of software, made for the job | Many separate programs |
| **Loses power suddenly** | Copes well, if designed to | Needs care to avoid damaged files |
| **Good for** | Sensors, locks, valves, controls | Gateways, cameras, screens |

[[CAPTION:Table]] The two main choices for a connected device.

In the park, the soil sensors use microcontrollers and the gateway is a small Linux computer. The pump sensor could be either. It has mains power, but its job is simple, so a microcontroller will do.

## How small is small?

Among microcontrollers there is a huge range. An internet standard, RFC 7228, gives three handy names for the smallest devices:

| Name | Working memory | Program memory | What it can do |
| --- | --- | --- | --- |
| **Class 0** | Much less than 10 KB | Much less than 100 KB | Very little by itself. It needs a gateway's help to use the internet safely |
| **Class 1** | About 10 KB | About 100 KB | Can use the internet, with methods made for small devices |
| **Class 2** | About 50 KB | About 250 KB | Can use many of the same methods as larger computers |

[[CAPTION:Table]] The classes of small device in RFC 7228. The sizes are rough guides.

Many chips sold today are larger than Class 2. The names are still useful, because they make you ask whether the device can protect its own connection or needs something else to help.

## Questions to ask before you choose

1. **What must it do, and how quickly?** Reading a soil sensor every 15 minutes is easy. Listening to a pump 10,000 times a second is not.
1. **How is it powered?** A battery rules out a lot of choices straight away.
1. **How long must it last?** Check how long the maker promises to supply the part.
1. **How will you update it?** Safe updates usually need room for two copies of the software.
1. **How will it keep a secret?** See [hardware security](../cybersecurity/02-hardware-and-silicon-security.md).
1. **Does your team know it?** Good tools and familiar software can matter more than a faster chip.

Then leave room to grow. Software gets bigger over a product's life, and security fixes are part of the reason. If the first version fills the memory, there may be no second version.

## Sharing out the memory

A device keeps its software and settings in **flash memory**, which remembers them when the power is off. Decide early how to divide it, because changing the layout in a device that you have already sold is risky.

```mermaid
flowchart LR
    A["Start-up<br/>program"] --- B["Settings<br/>and keys"] --- C["Software<br/>copy 1"] --- D["Software<br/>copy 2"] --- E["Saved<br/>readings"]
```

[[CAPTION:Figure]] A common way to share out a device's memory.

- **The start-up program** checks the software and chooses which copy to run. Keep it small and protect it, because it is the hardest part to replace.
- **Settings and keys** need their own space, so that an update doesn't wipe them.
- **Two copies of the software** mean that a failed update leaves a working version. Make both spaces the same size. See [secure updates](../cybersecurity/04-secure-firmware-updates-ota.md).
- **Saved readings** fill whatever is left. [Storage](04-edge-storage-and-local-resilience.md) helps you to work out how much you need.

## Connecting the parts inside

Inside the box, the main chip talks to its sensors and radio over a few standard kinds of wiring. The names look alarming, but the choice is usually simple.

| Name | Good for | Watch out for |
| --- | --- | --- |
| **I2C** | Several slow parts sharing two wires, such as temperature sensors | One stuck part can block the others |
| **SPI** | Fast parts close to the chip, such as memory | Each part needs an extra wire |
| **UART** | One part that sends a stream, such as a mobile modem | Data can be lost if the chip isn't ready for it |
| **RS-485 and CAN** | Long cables in noisy places, such as a factory or vehicle | Needs extra parts, and care with the wiring |

[[CAPTION:Table]] Common ways to connect parts.

For cables that leave the box, plan for lightning, static and someone plugging in the wrong thing. That usually means protective parts at the socket.

### When a part stops answering

Sooner or later, a sensor will freeze. If the software waits for it for ever, the whole device freezes too. So:

- set a time limit on every wait
- have a way to restart the part, for example by switching its power off and on
- carry on with the rest of the job, and report the fault
- use a **watchdog**, a separate timer that restarts the device if the software stops. The [watchdog primer](../../primers/watchdog-timers.md) explains how

A soil sensor that reports "moisture unknown, battery fine" is far more useful than one that goes silent.

## Try before you commit

Use a ready-made development board first. For a few pounds, you can test the chip, the radio and the software before anybody designs a circuit. Try the hardest part first, not the easiest. If you're worried about the radio reaching the hut, find out in the first week.

## Before you choose

- [ ] We have written down the job, how often it happens and how many years it must last.
- [ ] There is room for two copies of the software, with space for them to grow.
- [ ] We know how long the maker will supply the main parts.
- [ ] We have tried the riskiest part on a development board.
- [ ] We know what the device does when each sensor stops answering.
