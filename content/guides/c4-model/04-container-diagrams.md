---
title: Container diagrams (level 2)
---

# Container diagrams (level 2)

A container diagram opens the box and shows the big parts: the things that run, and the things that store data. It's the most useful diagram for a technical team. It shows what you have to build, run and look after.

## The example

```plantuml
@startuml
!include <C4/C4_Container>

Person(resident, "Resident")

System_Boundary(sensor, "Air sensor") {
    Container(firmware, "Firmware", "C, FreeRTOS on ESP32-S3", "Measures the air, sends readings, installs updates")
    ContainerDb(flash, "Flash memory", "LittleFS", "Settings, keys, unsent readings and the next update")
}

System_Boundary(cloud, "Cloud service") {
    Container(broker, "Message broker", "MQTT", "Keeps a connection to every sensor")
    Container(worker, "Reading service", "Go", "Checks readings and stores them")
    Container(registry, "Device registry", "Python", "Knows each sensor, its owner and its settings")
    Container(alerts, "Alert service", "Go", "Decides when to tell somebody")
    ContainerDb(readings, "Readings", "TimescaleDB", "Every reading, by time")
    Container(api, "API", "GraphQL", "Answers the app")
}

Container(app, "Phone app", "Flutter", "Shows charts and alerts")

Rel(firmware, flash, "Reads and writes", "SPI")
Rel(firmware, broker, "Sends readings, gets settings", "MQTT over TLS")
Rel(broker, worker, "Passes on readings", "queue")
Rel(worker, readings, "Stores", "SQL")
Rel(worker, alerts, "Reports each reading", "queue")
Rel(api, readings, "Reads history", "SQL")
Rel(api, registry, "Reads and changes settings", "gRPC")
Rel(app, api, "Asks for data", "HTTPS")
Rel(resident, app, "Uses")
@enduml
```

[[CAPTION:Figure]] The parts of the air sensor and its cloud service.

The names of the technologies matter here. "Stores readings" is an idea. "TimescaleDB" is a thing that somebody has to back up.

## What counts as a container

Ask whether it runs or stores something by itself.

| Is it a container? | | Why |
| --- | --- | --- |
| The firmware in the device | Yes | It runs by itself |
| Settings in flash memory | Yes | The data is still there after a restart |
| The bootloader | Usually | It's a separate program, and it can fail by itself |
| A task in the firmware | No | It's part of the firmware. Draw it at level 3 |
| The processor's memory and timers | No | They're part of the processor |
| A library | No | It runs inside something else |

[[CAPTION:Table]] Deciding what goes in a level 2 diagram.

If a device has two processors with their own firmware, that's two containers. The link between them is worth an arrow.

## How to draw one

1. **Take one box from your context diagram** and draw it as an outline.
2. **Put in everything that runs or stores something.** For each, give a name, what it's made with and one sentence.
3. **Add the arrows.** Include the format of the data if it matters, such as JSON or CBOR.
4. **Follow one reading from start to finish.** If you can't get from the sensor to the phone, something is missing.

## Questions to ask it

- What happens when each part stops? Draw a cross through one and follow the arrows.
- Which arrows cross the internet? Those need encryption, a time limit and a retry.
- Where is the only copy of something? That's what you back up.
- Which parts does nobody look after?

If there are more than about fifteen boxes, split it. One diagram for the device and one for the cloud is easier to read than both together.

Next: [component diagrams](05-component-diagrams.md).
