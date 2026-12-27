---
title: Component diagrams (level 3)
---

# Component diagrams (level 3)

A component diagram opens one container and shows the main pieces inside. It's for the people who work on that part.

You don't need one for every container. Draw it when new people keep asking the same questions, or when you're about to change how the pieces fit together.

## Example: the firmware

```plantuml
@startuml
!include <C4/C4_Component>

Container_Boundary(fw, "Firmware") {
    Component(power, "Power manager", "task", "Decides when to sleep and when to wake")
    Component(sampler, "Sampler", "task", "Takes readings and averages them")
    Component(driver, "Sensor driver", "library", "Talks to the sensor chip")
    Component(network, "Network manager", "task", "Connects, and tries again when that fails")
    Component(mqtt, "MQTT client", "task", "Sends readings and receives commands")
    Component(updater, "Updater", "task", "Downloads new firmware and checks it")
    Component(settings, "Settings store", "library", "The only way to read or change settings")
}

Container_Ext(chip, "Air sensor chip", "BME688")
ContainerDb_Ext(flash, "Flash memory", "LittleFS")
Container_Ext(broker, "Message broker", "MQTT")

Rel(power, sampler, "Time to measure", "event")
Rel(power, network, "Time to connect", "event")
Rel(sampler, driver, "Takes a reading", "function call")
Rel(driver, chip, "Reads registers", "I2C")
Rel(sampler, mqtt, "Hands over readings", "queue")
Rel(network, mqtt, "We're online", "event")
Rel(mqtt, broker, "Sends and receives", "MQTT over TLS")
Rel(mqtt, updater, "There's an update", "queue")
Rel(updater, flash, "Writes the new image", "SPI")
Rel(mqtt, settings, "Changes a setting", "function call")
Rel(settings, flash, "Reads and writes", "LittleFS")
@enduml
```

[[CAPTION:Figure]] The main pieces of the firmware.

The labels say how the pieces talk: a function call, a queue or an event. In firmware that matters more than almost anything. A function call waits, and a queue doesn't.

## Say what runs when

A diagram can't show everything about timing. A small table next to it can.

| Component | Runs | Priority | Take care with |
| --- | --- | --- | --- |
| Power manager | When something happens | Highest | Don't sleep while a message is waiting |
| Sampler | On a timer | High | It waits for the sensor chip |
| Network manager | When the connection changes | Normal | It can take many seconds |
| MQTT client | When there's something to send | Normal | It waits for the network |
| Updater | In the background | Lowest | It mustn't delay a reading |
| Sensor driver, settings store | Inside whoever calls them | Same as the caller | Two callers at once need a lock |

[[CAPTION:Table]] How the firmware's components run.

If two tasks use the same bus or the same setting, this is where you'll notice.

## Example: the reading service

The same kind of diagram works for a service in the cloud.

```plantuml
@startuml
!include <C4/C4_Component>

Container_Boundary(worker, "Reading service") {
    Component(consumer, "Consumer", "goroutines", "Takes messages from the queue")
    Component(validator, "Validator", "package", "Rejects anything that doesn't make sense")
    Component(converter, "Converter", "package", "Turns raw values into units")
    Component(writer, "Batch writer", "goroutine", "Stores many readings at once")
}

Container_Ext(broker, "Message broker", "MQTT")
ContainerDb_Ext(readings, "Readings", "TimescaleDB")
Container_Ext(alerts, "Alert service", "Go")

Rel(broker, consumer, "Passes on readings", "queue")
Rel(consumer, validator, "Raw message", "channel")
Rel(validator, converter, "Checked message", "channel")
Rel(converter, writer, "Reading", "channel")
Rel(converter, alerts, "Reading", "queue")
Rel(writer, readings, "Stores in batches", "SQL")
@enduml
```

[[CAPTION:Figure]] The main pieces of the reading service.

It raises good questions. What happens to a message that the validator rejects? If the service stops, are the readings in the batch writer lost?

## Mistakes to avoid

- **Drawing every file.** A component is a group with a job. A file of string functions isn't one.
- **Drawing two containers in one diagram.** Do the firmware and the cloud service separately.
- **Drawing it once.** Level 3 changes often. If nobody will keep it up to date, a good README is better.

Next: [Structurizr](06-structurizr-dsl-reference.md).
