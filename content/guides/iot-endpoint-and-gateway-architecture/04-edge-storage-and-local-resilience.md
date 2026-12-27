---
title: Edge storage and local resilience
---

# Edge storage and local resilience

Imagine rubbing out an old address before you write in the new one, and being called away halfway through. Now you have neither. If you write the new address first and then cross out the old one, you are never without an address.

Devices face this all the time. The power can go off at any instant, including the worst one. The connection can vanish for a week. A good device copes with both, and nobody has to visit.

## If the power goes off while saving

The safest habit is the one with the address book: **never change the only copy**. Write the new version somewhere else, check it, and then switch over in a single step.

```mermaid
flowchart LR
    A["Old copy<br/>still in use"] --> B["Write the new copy<br/>somewhere else"]
    B --> C["Check it"]
    C --> D["Switch to<br/>the new copy"]
    B -.->|"Power fails"| A
    C -.->|"Power fails"| A
```

[[CAPTION:Figure]] Whenever the power fails, there is one complete copy to use.

You don't have to write this yourself. **LittleFS** is a free file system for small devices that works this way. On a Linux gateway, a good database does the same job.

But using a safe file system doesn't make everything safe. If one setting depends on another, save them together. Otherwise, the device could start with a new pump speed and an old time limit.

Test it by cutting the power at random moments, hundreds of times, while the device is busy saving. A cheap timer switch will do the job overnight.

## Memory that wears out

Flash memory can only be erased so many times. A common kind allows about 100,000 erases for each block. That sounds like plenty, but look at two ways of using it:

| What the device does | How long the block lasts |
| --- | --- |
| Erases the same block once a minute to update a counter | About 10 weeks |
| Adds 64 bytes a minute, and only erases the 4 KB block when it is full | About 12 years |

[[CAPTION:Table]] Two ways to save something every minute, using memory with 100,000 erases.

Both save something every minute. The difference is that one erases 1,440 times a day, and the other about 22 times.

- Collect small changes in working memory and save them together.
- Save what changed, not everything.
- Leave plenty of free space, so that wear can be spread around. LittleFS spreads it over the free blocks only.
- Do the sum for the whole life of the product.

There is a balance here. Anything still in working memory is lost if the power goes. Decide how many minutes of readings you can afford to lose.

## If the connection goes away

Keep the readings, and send them later. This is called **store and forward**. First, work out how long you can wait:

> One soil sensor sends 24 messages a day, and each needs about 50 bytes. That's 1,200 bytes a day. For all 60 sensors, the gateway needs about 72 KB a day, or a little over 2 MB for a month.

A month of readings from the whole park takes less room than one photograph. A camera would be a very different sum.

### What to keep when it's full

Space runs out eventually, so decide what goes first. If you don't decide, the device will simply keep whatever arrived first, or crash.

| Kind of message | Example | When space runs short |
| --- | --- | --- |
| **Must arrive** | "The pump has overheated" | Keep it to the end, in its own space |
| **Useful** | Hourly soil readings | Replace old readings with a daily summary |
| **Nice to have** | Details for finding faults | Delete the oldest first |

[[CAPTION:Table]] Deciding in advance what matters most.

Give the first kind its own reserved space. Otherwise, a month of soil readings could leave no room for the one message that matters.

### When it comes back

Reconnecting causes problems of its own.

- **Everyone returns at once.** After a power cut, every device calls at the same moment and the service falls over. Make each one wait for a random time first.
- **Messages arrive twice.** The device sends a reading, but the reply is lost, so it sends it again. Number each message, so that the service can ignore the second.
- **Old news looks new.** Record when the reading was *taken*, not when it was sent. Send urgent messages first.
- **Commands go stale.** "Turn on the pump" may be a bad idea two days later. Give commands a time limit.

And don't delete a message until the service confirms that it has arrived. Sending it isn't enough.

### Carry on without help

The most important question is what the device does by itself. If the pump overheats while the network is down, it must stop. It can't wait for permission.

Anything that keeps people or equipment safe should work with the cable pulled out.

## If the software crashes

"It restarted, and we don't know why" is a miserable fault report. Have the device leave itself a note:

- why it restarted, such as a power cut, a crash or the watchdog timer
- which version of the software it was running
- where in the software it was at the time
- how long it had been running

Save the note before restarting, if you can, and send it when the connection returns. One crash is a puzzle. The same note from 40 devices is an answer.

Check what the note contains before you send it. A copy of the device's memory may include keys or personal information.

The [offline storage standard](../../standards/iot-edge-offline-storage.md) has more technical detail.

## Before you launch

- [ ] We have cut the power many times while the device was saving, and it recovered.
- [ ] We have worked out how long the memory will last.
- [ ] We know how many days the device can store, and what it deletes first.
- [ ] We have disconnected the network for longer than that, then reconnected it.
- [ ] Safety functions work with no connection at all.
- [ ] After a crash, we can find out why.
