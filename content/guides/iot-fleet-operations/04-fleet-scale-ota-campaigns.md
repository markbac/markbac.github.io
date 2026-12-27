---
title: Fleet-scale OTA update campaigns
---

# Fleet-scale OTA update campaigns

A new recipe goes to one table before it goes on the menu. If it's a disaster, four people have a bad evening, not four hundred.

Software updates sent through the air (often called **OTA**, for "over the air") deserve the same care. The [security guide](../cybersecurity/04-secure-firmware-updates-ota.md) explains how to protect an update, and how one device goes back to its old software if the new one fails. This chapter is about the other 4,999.

## Widen the circle slowly

```mermaid
flowchart LR
    A["Our own<br/>5 boxes"] --> B["Willing towns<br/>50 boxes"]
    B --> C["A mixture<br/>500 boxes"]
    C --> D["Everyone<br/>5,000 boxes"]
    A -.-> S["Stop, and find out why"]
    B -.-> S
    C -.-> S
```

[[CAPTION:Figure]] Each step is about ten times larger than the last. Any of them can stop.

### Why not go from 5 to 5,000?

Because small groups miss rare faults. Suppose that an update breaks one box in every hundred. What is the chance that you'll see it?

```mermaid
xychart-beta
    title "Chance of seeing a fault that breaks 1 box in 100"
    x-axis ["5 boxes", "50 boxes", "500 boxes"]
    y-axis "Per cent" 0 --> 100
    bar [5, 39, 99]
```

[[CAPTION:Figure]] A small test can pass by luck. A test of 500 almost certainly finds the fault.

If you sent that update to everyone, 50 boxes would break. With the steps above, you'd probably find it after about five.

### Choose a mixture

The first group is often made up of new devices with good signals, sitting on engineers' desks. They'll be fine. Include the awkward ones on purpose:

- the oldest model that you still support
- weak signals and old batteries
- the oldest software still in use
- unusual settings, and the customer who uses everything

Ask before you include a customer. Early updates suit people who don't mind a surprise. A hospital isn't one of them.

## Decide when to stop before you start

Halfway through, everyone wants to finish. So write the rules down first.

| Sign | Example limit | Why it matters |
| --- | --- | --- |
| Boxes going back to the old software | More than 1 in 200 | The update doesn't work for them |
| Boxes that haven't reported since | Any more than usual | They may be broken, and can't tell you |
| Restarts | Twice the usual number | It may run for an hour, then crash |
| Battery use | 10% more than before | It will look fine for weeks |
| Calls from customers | More than usual | People notice things that you don't measure |

[[CAPTION:Table]] Example limits. Set your own by looking at a normal week first.

In a small group, use judgement as well. One failure among five boxes is already 20%.

Let the system stop by itself when it reaches a limit. Starting again should take a person, and a reason.

Then allow enough time. A battery problem won't show in a day. A fault that appears on the first of the month needs a first of the month.

## Think about the person at the other end

- **Choose a good moment.** Don't restart the box while it's watering. Let the device wait until it isn't busy.
- **Let customers have a say.** Give them a time window, or a chance to delay. Set a final date for security repairs.
- **Tell them what's new.** Two plain sentences are better than "bug fixes and improvements".
- **Check the battery.** Don't start an update that the device may not have the power to finish.

## Send less

A full copy of the software might be 1 MB. For 5,000 boxes that's 5 GB, which costs money on a mobile network and takes energy from every battery.

You can send only the differences between the old version and the new one. If they come to 60 KB, the total falls to 300 MB. The catch is that differences only work from one exact starting version, so you may need several sets, plus the full copy for everyone else.

Whichever you send, the device should be able to carry on after a dropped connection. Starting again from the beginning wastes the most when the signal is worst.

## Know where every device is

At any moment, you should be able to count the boxes at each stage:

```mermaid
flowchart LR
    A["Waiting"] --> B["Downloading"]
    B --> C["On trial"]
    C --> D["Finished"]
    C --> E["Went back"]
    B --> F["Stuck"]
```

[[CAPTION:Figure]] The stages of an update, as seen from the office.

"Stuck" is the one that gets forgotten. Some boxes will be out of signal, switched off or in a cupboard. Try them again later, but don't let them hold up the rest.

### The long tail

You'll never reach 100% in a week. Months later, a few boxes will still be running old software. Decide:

- how long you'll support each old version
- whether a very old box can jump straight to the latest version, or needs a step in between
- what to do about a security weakness in boxes that won't update

Test the jump from the oldest version. It's the one most likely to fail, and the one that people test least.

## Before each update

- [ ] We have written down the steps, the limits and who can restart it.
- [ ] The early groups include old, weak and awkward devices.
- [ ] It stops by itself if too many devices fail or go quiet.
- [ ] Updates wait for a quiet moment and enough battery.
- [ ] We have tested an update from the oldest version still in use.
- [ ] We know how many devices are at each stage, including the stuck ones.
