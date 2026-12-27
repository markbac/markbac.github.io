---
title: Offline storage and synchronisation
---

# Offline storage and synchronisation

Devices lose their connection. It may be for a minute or for three weeks. A good device keeps working, remembers what happened, and catches up later without losing anything or sending it twice.

```mermaid
flowchart LR
    A["Something<br/>is measured"] --> B["Save it<br/>in the device"]
    B --> C{"Connected?"}
    C -->|No| D["Keep it"]
    D --> C
    C -->|Yes| E["Send it"]
    E --> F{"Did the server<br/>say yes?"}
    F -->|No| D
    F -->|Yes| G["Now it<br/>can go"]
```

[[CAPTION:Figure]] Save first and send second. Only let go when the server confirms it.

## How long must it last?

Start with numbers:

1. How big is one record, and how often do you make one?
2. How long might the device be offline? Ask people who've used similar devices, not only the ones who wrote the specification.
3. What do you do when it's full?

For example, 64 bytes every minute is 90 KB a day. Two weeks is about 1.3 MB. Now you know what size of memory to buy, and it's much better to know before the board is made.

## Choosing the memory

| Memory | How often you can write to it | Good for |
| --- | --- | --- |
| **NOR flash** | About 100,000 erases for each block | Firmware, settings and small logs. The usual choice |
| **NAND flash** | Fewer. Often 10,000 to 100,000 | Lots of data. It needs software that handles bad blocks |
| **EEPROM** | A million or more | A few small values, such as calibration |
| **FRAM** | Almost no limit | Values that change all the time |
| **eMMC and SD cards** | It depends. The card manages it | Devices that run Linux |

[[CAPTION:Table]] Typical numbers. Always use the ones in the datasheet of your part.

## Flash wears out

You can't change a byte in flash and leave the rest alone. You have to erase a whole block first, often 4 KB. Each block only survives so many erases.

It matters a great deal how you use it. Take one 4 KB block that lasts 100,000 erases:

| What you do every minute | Erases a day | The block lasts |
| --- | --- | --- |
| Add a 64-byte record, and erase when the block is full | 22.5 | About 12 years |
| Erase the block to change one 4-byte counter | 1,440 | About 10 weeks |

[[CAPTION:Table]] The same block, and nearly the same data. The second product fails before its first birthday.

So add to the end rather than changing things in place, and spread the work over many blocks.

## Use a file system made for flash

[LittleFS](https://github.com/littlefs-project/littlefs) is a good default for a small processor with NOR flash. It survives losing power in the middle of a write, and it uses little memory. It also spreads writes over the free blocks.

It has limits. It doesn't count erases, and it doesn't move data that never changes, so a nearly full disk wears out faster. Leave plenty of free space, and do the sum above for your product.

Don't use FAT directly on a flash chip. It writes to the same place again and again, and losing power at the wrong moment can damage all of it. On an SD card the wear is handled for you, but the second problem remains.

## Not everything is equally important

| What | Where | When there's no room |
| --- | --- | --- |
| **Alarms and security events** | Flash, in a space of their own | Keep them to the very end |
| **Normal readings** | Flash | Combine old ones, then drop the oldest |
| **Debug messages** | Memory only | Drop them first |

[[CAPTION:Table]] Decide this early. When the memory is full, it's too late to think about it.

Combining works well for readings. Sixty readings from an hour can become one record with the lowest, the highest and the average. Mark the record, so that nobody mistakes it for the real thing.

Keep a count of what you dropped, and send it. A gap that you know about is much better than one that you don't.

## Sending it later

**Number every record.** Use a counter that never goes backwards, even after a restart. Then the server can see what's missing.

**Send in batches, and move forward only when the server agrees.**

```mermaid
sequenceDiagram
    participant D as Device
    participant S as Server

    D->>S: Records 101 to 150
    S-->>D: Got them
    Note over D: Remember 150.<br/>The space is free again.
    D->>S: Records 151 to 200
    Note over D,S: The connection drops
    D->>S: Records 151 to 200, again
    S-->>D: Got them
```

[[CAPTION:Figure]] The device remembers how far it got.

**Expect duplicates.** If the connection drops after the server saved a batch but before the device heard, the device sends it again. The server should recognise the device and the record number, and store it once. It should still answer "got it", or the device will never stop.

**Don't all come back at once.** When a big outage ends, thousands of devices connect in the same second. Make each wait a random time first, and wait longer after each failure.

**Send what matters first.** Today's alarm should go before last week's temperatures.

**Remember that clocks can be wrong.** A device that started without a connection may not know the time. Record how long it had been running, and work out the real time when you know it.

## Try it

1. Pull out the power while it's writing. Do this hundreds of times, with a machine if you can.
2. Fill the memory completely, and see what it drops.
3. Leave it offline for longer than you planned.
4. Cut the connection halfway through a batch, and look for missing and repeated records.
5. Reconnect many devices at the same moment.
