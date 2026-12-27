---
title: Scalable telemetry ingestion
---

# Scalable telemetry ingestion

A village post office handles a steady trickle of letters. On the last posting day before Christmas, everyone comes at once. The staff don't sort each letter while the queue waits. They drop it in a sack, and the sorting happens later.

A service that collects readings needs the same trick. Accept each message quickly, put it somewhere safe and deal with it afterwards. The readings are often called **telemetry**, and collecting them is called **ingestion**.

## Start with a sum

People often fear the everyday traffic, when it's the unusual day that hurts. Each box sends one message an hour, so:

> 5,000 boxes × 24 hours = 120,000 messages a day. That's fewer than two a second.

One small computer could manage that. Now suppose that a mobile network fails for an hour and then comes back. All 5,000 boxes notice at the same moment.

| What happens | Messages each second |
| --- | --- |
| A normal hour | Fewer than 2 |
| Everyone returns within one second | 5,000 |
| Everyone waits for a random time, up to ten minutes | About 8 |

[[CAPTION:Table]] The same boxes on the same day. Only the waiting is different.

The random wait costs almost nothing, and it has to be in the device. You can't add it during the emergency. If a connection fails again, wait longer each time, and keep the random part.

## Keep the parts separate

```mermaid
flowchart LR
    A["5,000 boxes"] --> B["Front door<br/>Checks who it is"]
    B --> C["Queue<br/>Keeps messages safe"]
    C --> D["Save the readings"]
    C --> E["Check for problems"]
    C --> F["Update the<br/>latest settings"]
```

[[CAPTION:Figure]] The queue lets each part work at its own speed.

- **The front door** checks each device and accepts its messages. Keep it simple, because everything depends on it.
- **The queue** holds messages until somebody has dealt with them. If the database is down for an hour, nothing is lost.
- **The workers** each do one job. If one fails, the others carry on.

This also makes change easier. To add a new report, connect another worker to the queue. You don't have to touch the front door.

### Do you need a big system?

Products such as [Kafka](../../primers/kafka-event-streaming.md) can handle enormous fleets, but they also need looking after. For a few thousand devices, a cloud provider's own queue, or even a well-run database, may be enough. Do the sum first, then choose. It should be easy to replace the queue later if the parts are separate.

## Expect messy messages

The messages that arrive are not the messages you imagined.

| What arrives | Why | What to do |
| --- | --- | --- |
| The same message twice | The reply was lost, so the device tried again | Number each message, and ignore repeats |
| Messages in the wrong order | One was delayed on the way | Sort by the time of the reading, not when it arrived |
| Last week's readings | The box was out of signal | Accept them, but don't raise an alarm about last week |
| A reading from 1970 | The device lost track of the date | Mark it, and use the time it arrived |
| 6,000 degrees | A sensor is broken | Keep it, mark it, and leave it out of the averages |
| Something unreadable | A fault, or an attack | Put it aside to look at, and carry on |

[[CAPTION:Table]] Six kinds of awkward message.

The last one matters. One bad message must never stop the ones behind it.

Old software lasts for years, too. When you change the layout of a message, the service has to understand both versions until the last old device has been updated.

## Stop one device from spoiling it for the rest

A faulty box might send a thousand messages a minute. Set a limit for each device and for each customer. When one goes over, slow it down and tell someone. The limit protects everyone else, and it often gives you the first sign of a fault.

When the whole service is struggling, decide what to drop first. "The valve is stuck open" must get through. Details for fault-finding can wait.

## How long should you keep it?

Our 5,000 boxes send nearly 44 million messages a year. Storage is cheap, but it isn't free, and searching through it all gets slower.

| Age | Keep | Because |
| --- | --- | --- |
| Up to 3 months | Every reading | People are still asking questions about it |
| Up to 3 years | One summary a day | It shows seasons and trends in a fraction of the space |
| Older | Only what someone needs | Otherwise you're paying to store a risk |

[[CAPTION:Table]] An example plan. Yours depends on what people really use.

If the readings say anything about a person, such as when a home is empty, privacy law applies. Collect only what you need, say why, and delete it on time.

Before you delete the detail, ask who might miss it. An engineer studying a slow fault may need a year of full readings from a few devices.

## Before you launch

- [ ] We know the normal number of messages each second, and the worst.
- [ ] Devices wait for a random time before they reconnect.
- [ ] We have turned everything off and on again with a realistic number of devices.
- [ ] If the database stops for an hour, we lose nothing.
- [ ] One bad message, or one noisy device, doesn't affect the others.
- [ ] We have agreed what to keep, for how long, and who deletes it.
