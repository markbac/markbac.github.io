---
title: Hardware and silicon security
---

# Hardware and silicon security

A cash machine is built on the assumption that a stranger will stand in front of it with plenty of time. Most connected devices are in the same position, but without the steel. Someone can unscrew your product, take it home and work on it all weekend.

You can't stop a determined person from opening one box. You can make sure that opening one doesn't open them all.

## Start with something you can trust

If software checks other software, what checks the first piece? The answer has to be something that can't be changed. That is usually a small program built into the chip at the factory, plus a key or a fingerprint of a key that is locked in for good. Together they are called the **root of trust**.

Everything else is checked in turn, starting from there. This is **secure boot**.

```mermaid
flowchart LR
    A["Built into the chip<br/>Cannot be changed"] -->|"Checks the signature"| B["Start-up program"]
    B -->|"Checks the signature"| C["Main software"]
    B -->|"Check fails"| D["Try the previous good version,<br/>or stop"]
```

[[CAPTION:Figure]] In secure boot, each stage checks the next before handing over.

In the park, this means that someone who swaps the memory chip ends up with a box that won't start their software.

Three points decide whether it really works:

- **No way round it.** A recovery mode that skips the check is a back door, however useful it is in the factory.
- **Every stage is covered.** One unchecked stage breaks the chain.
- **The signing key is well guarded.** Anyone who has it can make software that every device will accept. [Secure updates](04-secure-firmware-updates-ota.md) covers this.

The [bootloaders primer](../../primers/bootloaders.md) explains how this works inside the device.

## Where to keep the keys

A device needs a secret of its own to prove who it is. Where you keep that secret matters more than how long it is.

| Where the key lives | What it stops | Good for |
| --- | --- | --- |
| In ordinary memory, unprotected | Very little; anyone who copies the memory has the key | Prototypes only |
| In memory that the chip encrypts | Copying a separate memory chip | Many everyday products |
| In a protected area of the main chip | Mistakes and break-ins in the main software | Products with software from several sources |
| In a separate security chip | Most attempts to read the key, even with the device in hand | Products worth stealing, or that can cause harm |

[[CAPTION:Table]] Places to keep a device's key, from weakest to strongest.

A security chip, often called a **secure element**, does the calculations itself and never hands over the key. It adds cost, and you need to plan how it is set up in the factory.

Whichever you choose, **give every device a different key**. This one decision limits the damage more than any other. If all 400 boxes share a key, one stolen box is a problem for every park.

## Close the service door

Engineers need a way into the chip while they develop the product. It is usually a small connector on the board, called a **debug port**. Left open, it gives everyone else the same access.

Closing it has a cost, because you may want to examine a box that comes back faulty.

| Choice | Advantage | Drawback |
| --- | --- | --- |
| Leave it open | Easy to repair and investigate | Anyone can read or change the software |
| Lock it, with a secret to unlock it | You can still examine returned devices | You must look after one more secret, different for each device |
| Close it for good | Nothing to steal | You can't look inside a faulty device |

[[CAPTION:Table]] Three ways to handle the debug port on a finished product.

For most products, lock or close it in the factory, and test on a finished unit that the lock works. Check what your chip really does, too. On some chips, a full erase removes the lock along with the contents. That protects your software, but it lets someone reuse the hardware.

> [!CAUTION]
> Many chips set these options by burning tiny fuses, and that can't be undone. Try the whole process on a few boards that you can afford to lose before you run it on a production line.

## Attacks on the hardware itself

Some attackers go further. They might cut the power for an instant to make the chip skip a check, or measure its power use to work out a key. These attacks take skill, time and access to the device.

Don't try to invent your own defence. Choose a chip whose maker designed and tested it to resist these attacks, and ask for the evidence. Then make the prize small: if each device holds only its own key, a week of careful work wins one box.

## How much is enough?

Let the threat model decide. These questions help:

1. **Can strangers reach it?** A box in a park needs more than a box in a locked plant room.
1. **What could it do to someone?** A soil sensor and a gas valve deserve different care.
1. **What does it hold?** Look for keys, personal information and designs you want to keep private.
1. **How long will it be out there?** Over ten years, someone will have time to try.

| Product | A sensible level |
| --- | --- |
| Soil sensor in a locked greenhouse | Own key, encrypted memory, debug port locked |
| Watering controller in a public park | All of that, plus secure boot and an alert if the case is opened |
| Controller for a gas valve | All of that, plus a security chip and an independent security test |

[[CAPTION:Table]] Examples of matching the protection to the risk.

## Before you go to production

- [ ] Every device has its own key, and we know where it is stored.
- [ ] A device refuses to run software that we didn't sign, and we have tried it.
- [ ] The debug port is locked or closed on a finished unit, and we have checked.
- [ ] No test password or test key is left in the product.
- [ ] We know what an attacker gains from taking one device apart.
