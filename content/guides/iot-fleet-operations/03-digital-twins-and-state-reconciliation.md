---
title: Digital twins and state reconciliation
---

# Digital twins and state reconciliation

You leave a note on the kitchen table: "Please feed the cat at six." You don't need the other person to be there when you write it. They see the note when they come in, feed the cat and tick it off. Now you both know where things stand.

Many devices are out of the house most of the time. They sleep to save power, or lose their signal. So instead of calling the device, you leave it a note in the web service. This is often called a **device shadow**, or a **digital twin**.

## Two lists

The note has two sides:

- **Wanted:** how we would like the device to be. People and programs write this side.
- **Reported:** how the device says it is. Only the device writes this side.

| Setting | Wanted | Reported | |
| --- | --- | --- | --- |
| Water for | 5 minutes | 5 minutes | Agreed |
| Start at | 6:00 | 7:00 | Still to do |
| Battery | | 71% | For information |

[[CAPTION:Table]] The two sides of the note for box 001. Any difference is work still to be done.

When the box wakes, it asks what's different, makes the change and reports back.

```mermaid
sequenceDiagram
    participant P as Park manager
    participant S as Web service
    participant B as Box 001
    P->>S: Start at 6:00, please
    S->>P: Noted. The box hasn't seen it yet
    Note over B: Asleep
    B->>S: I'm awake. Anything new?
    S->>B: Start at 6:00
    Note over B: Checks it, saves it, uses it
    B->>S: I now start at 6:00
    S->>P: Done
```

[[CAPTION:Figure]] The change waits until the box is ready for it.

If the manager changes their mind twice while the box is asleep, it doesn't matter. The box only sees the latest version.

## Tell people the truth

Look at the second message in that drawing. The service says "Noted", not "Done". Many products get this wrong. The screen shows the new setting at once, and the user goes home believing that it has happened.

Show three states instead: **waiting**, **done** and **refused**. If a change has been waiting for longer than usual, say so, and say when the device was last heard from.

## The device has the last word

The device is the only one that knows what is happening around it. It should check each change before it accepts it:

1. **Does it make sense?** "Water for minus five minutes" should be refused.
1. **Is it safe here and now?** The battery may be too low, or the pipe may be frozen.
1. **Has it been saved?** Save the change before you report it. Otherwise, a power cut could undo it without anybody knowing.

If it says no, it should report why and keep its old setting. A refusal that nobody sees looks exactly like a device that is still asleep.

## Notes and orders are different

"Start at 6:00" describes how things should be. It is still true tomorrow. "Water now" is an order, and it is only true for a moment.

Don't put orders on the note. If the box is out of signal, it could wake two days later and start watering in the middle of a wedding.

| | A setting | An order |
| --- | --- | --- |
| **Example** | Start at 6:00 | Water now |
| **If the device is asleep** | Wait for it | Give up after a time limit |
| **If it arrives twice** | No harm done | It might water twice, so number each order |
| **Finished when** | Both sides agree | The device says that it has done it |

[[CAPTION:Table]] Why settings and orders need different treatment.

## Settings for many devices at once

Nobody wants to change 5,000 notes by hand. Set most things once, for everybody, and allow exceptions:

```mermaid
flowchart LR
    A["Every box<br/>Water for 5 minutes"] --> B["One town<br/>Water for 8 minutes"]
    B --> C["Its sandy beds<br/>Water for 12 minutes"]
    C --> D["Box 001<br/>Nothing special"]
```

[[CAPTION:Figure]] Box 001 waters for 12 minutes, because the closest setting wins.

This saves a lot of work, with two warnings:

- **Show where a setting came from.** "12 minutes, set for sandy beds" saves an hour of puzzling.
- **Treat a big change like a software update.** One wrong number for every box can do as much damage as a bad update. Try it on a few first, as the [next chapter](04-fleet-scale-ota-campaigns.md) describes.

## When two people change the same thing

Two managers open the settings for the same box. One saves a change, and then the other saves an older copy over the top. The first change vanishes, and nobody is told.

The usual answer is to number each version of the note. When you save, you say which version you started from. If someone else has changed it since, the service asks you to look again.

## Keep it small

The note is for settings and a short summary of the device's health. Don't use it for every reading, or it grows large and slow. Readings belong in the [collection system](02-scalable-telemetry-ingestion.md).

The [device shadows primer](../../primers/digital-twins-and-device-shadows.md) shows what one of these notes looks like in practice.

## Before you launch

- [ ] The screen shows whether a change is waiting, done or refused.
- [ ] A device refuses a setting that is unsafe, and says why.
- [ ] A saved setting survives a power cut.
- [ ] Orders have a time limit, and are safe if they arrive twice.
- [ ] We can see where each setting came from.
- [ ] We have tried a change that affects every device on a small group first.
