---
title: Zero-touch device onboarding
---

# Zero-touch device onboarding

When you arrive at a good hotel, you show your passport once and you're given a room key. The passport proves who you are. The key opens one door, for as long as you're staying.

A new device can join a fleet in the same way. It leaves the factory with something that proves who it is. The first time it's switched on, it swaps that proof for a key to the right service. Nobody types a password, and the person who fits it can put the lid on and go home. This is called **zero-touch onboarding**.

## Is it worth it?

Setting up one device by hand might take ten minutes. For 5,000 boxes, that's more than 800 hours, or about five months of one person's work. People also make mistakes, and a mistyped password on top of a post means a second visit.

If you'll only ever have 20 devices, setting them up by hand may be fine. Decide early, though, because the factory has to do its part before the first box is sold.

## How a device joins

The new box talks to two services. The first checks who it is, and the second is the one it uses every day.

```mermaid
sequenceDiagram
    participant B as New box
    participant J as Joining service
    participant S as Everyday service
    Note over B: Switched on for the first time
    B->>J: Here is my factory certificate
    Note over J: Is it genuine?<br/>Is it on our list, and who owns it?
    J->>B: Here is your everyday certificate,<br/>and the address to use
    B->>S: Connects with the everyday certificate
    S->>B: Here are your settings
```

[[CAPTION:Figure]] A new box introduces itself once, then uses its everyday certificate.

The device has two certificates because they do different jobs:

| | Factory certificate | Everyday certificate |
| --- | --- | --- |
| **Like** | A passport | A hotel key |
| **Used for** | Joining, and starting again after a problem | All normal messages |
| **Lasts** | The life of the device | A set time, such as a year, then it's renewed |
| **If it leaks** | Block the device | Cancel it and issue another |

[[CAPTION:Table]] Two certificates with two jobs.

The private key behind each certificate should be made inside the device and never leave it. [Network security](../cybersecurity/03-transport-and-network-security.md) explains certificates in more detail.

You don't have to invent any of this. Large cloud services have joining services built in. There are also open standards: **EST** (RFC 7030) for asking for certificates, and [LwM2M](../../primers/lwm2m.md) for small devices.

## Keep a good list

The joining service needs to know which devices are yours. So the factory must send you a record of each one: its serial number, its model and its certificate. The [factory test standard](../../standards/device-serialisation-and-factory-test.md) covers how.

A genuine device isn't always a welcome one. Check the list as well as the certificate, and decide what happens to:

- a box that was reported stolen
- a box that failed its factory test but has been switched on anyway
- a box that has already joined, and now seems to be joining from somewhere else
- a box that nobody has claimed yet

### Who does it belong to?

Knowing that a box is genuine doesn't tell you which town it belongs to. Someone has to make that link. You could record it when the order is packed, or let the person who fits it scan a label.

Whichever you choose, plan for mistakes. Two boxes will be swapped in a van one day. Putting that right should take a minute in the office, not a trip to both posts.

## If it uses a mobile network

A SIM card ties a device to one mobile company. Changing it by hand means a visit. An **eSIM** can be changed from a distance, so the same box can be sold in several countries or moved if a company raises its prices. A standard called SGP.32 describes how to do this for connected devices.

Test the change before you depend on it. A device that switches to a company with no signal at that spot can't ask for help. It needs to be able to switch back by itself.

## When it goes wrong

The person at the post has no screen and no idea what a certificate is. Give them something simple:

| Light | Meaning | What to do |
| --- | --- | --- |
| Flashing slowly | Looking for a signal | Wait two minutes |
| Flashing quickly | Connected, and joining | Wait one minute |
| Steady green | Finished | Put the lid on |
| Steady red | Something is wrong | Ring us, and read out the number on the label |

[[CAPTION:Table]] Four lights can replace a long manual.

The device should also keep trying, waiting a little longer each time. A box fitted on a Friday, when the service is down, should be working by Saturday without a visit.

## Leaving the fleet

Devices are sold, scrapped, stolen and replaced. This stage is easy to forget, because nobody is excited about it.

- **Sold or passed on:** remove the old owner's data and access before the new owner joins.
- **Scrapped:** wipe its keys and cancel its certificates, so that nobody can use them.
- **Replaced:** let the new box take over the old one's settings and history.
- **Stolen:** block it, and keep a record in case it reappears.
- **No longer supported:** tell customers in good time, and decide what the device will still do.

## Before you launch

- [ ] Someone who has never seen the product can fit one without ringing us.
- [ ] A genuine device that isn't on our list can't join.
- [ ] We can move a device to a different customer without visiting it.
- [ ] A device that has been in a cupboard for two years can still join.
- [ ] We have blocked a device, and checked that it stays out.
- [ ] We know what happens to the data and keys when a device is scrapped.
