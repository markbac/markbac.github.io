---
title: Deployment, behaviour and common mistakes
---

# Deployment, behaviour and common mistakes

The four levels show what the parts are. They don't show where the parts run, or what happens first. Two more diagrams do that. The end of this page lists some common mistakes.

## Where it runs

A deployment diagram puts your containers on real things: boards, phones, servers and cloud services.

```plantuml
@startuml
!include <C4/C4_Deployment>

Deployment_Node(home, "Home") {
    Deployment_Node(board, "Sensor board", "battery powered") {
        Deployment_Node(mcu, "ESP32-S3", "processor with Wi-Fi and Bluetooth") {
            Container(firmware, "Firmware", "C, FreeRTOS")
        }
        Deployment_Node(nor, "Flash chip", "8 MB") {
            ContainerDb(flash, "Flash memory", "LittleFS")
        }
    }
    Deployment_Node(phone, "Phone", "iOS or Android") {
        Container(app, "Phone app", "Flutter")
    }
}

Deployment_Node(provider, "Cloud provider", "one region") {
    Deployment_Node(iot, "Managed MQTT") {
        Container(broker, "Message broker", "MQTT")
    }
    Deployment_Node(cluster, "Containers", "two or more copies") {
        Container(worker, "Reading service", "Go")
        Container(api, "API", "GraphQL")
    }
    Deployment_Node(dbs, "Managed database", "backed up daily") {
        ContainerDb(readings, "Readings", "TimescaleDB")
    }
}

Rel(firmware, flash, "Reads and writes", "SPI")
Rel(firmware, broker, "Sends readings", "MQTT over TLS")
Rel(broker, worker, "Passes on readings", "queue")
Rel(worker, readings, "Stores", "SQL")
Rel(api, readings, "Reads", "SQL")
Rel(app, api, "Asks for data", "HTTPS")
@enduml
```

[[CAPTION:Figure]] The same containers, now on the things they run on.

Draw one when the place matters. It answers questions such as: how many copies are there? What's in the same building? What fails together?

For a device, this is also where hardware belongs. Show the board, the chips and the power supply here, and keep them out of the container diagram. If somebody needs pin numbers, give them the circuit diagram.

## What happens in what order

A battery-powered device is asleep almost all the time. The interesting part is what it does in the few seconds when it's awake, and no box diagram shows that. A sequence diagram does.

```mermaid
sequenceDiagram
    autonumber
    participant T as Timer
    participant F as Firmware
    participant S as Sensor chip
    participant C as Message broker

    Note over F: asleep
    T->>F: Time to wake up
    F->>S: Power on and measure
    S-->>F: Here's the reading
    F->>S: Power off
    F->>C: Connect and send
    C-->>F: Got it
    F->>T: Wake me in five minutes
    Note over F: asleep
```

[[CAPTION:Figure]] One waking period, from start to finish.

Now you can ask good questions. How long does step 5 take when the signal is weak? What if step 6 never comes? Those two answers decide how long the battery lasts.

C4 has its own version, called a dynamic diagram. It uses the same boxes as the other levels, with numbers on the arrows. Use whichever your readers know.

Draw these for the few journeys that matter: starting up, sending a reading, installing an update, and coming back after losing the network.

## Common mistakes

| Mistake | What goes wrong | Do this instead |
| --- | --- | --- |
| Every source file is a box | Nobody can read it | Stop at things with a job of their own |
| Arrows without labels | People guess, and they guess differently | Say what happens and how |
| "The cloud" is one box at level 2 | It hides the parts that fail | Show the broker, the services and the databases |
| Pins and voltages next to services | Software people get lost, and so do hardware people | Put hardware in the deployment diagram |
| No sign of batteries, sleep or lost connections | The design works on a desk and fails in a house | Show what happens offline, and draw the waking period |
| Drawn once for a meeting | In six months it's wrong, and people still trust it | Keep it with the code, and change them together |

[[CAPTION:Table]] Six mistakes, and how to avoid them.

## Keeping them true

A wrong diagram is worse than none, because people believe it. Three habits help:

1. **Change the diagram in the same pull request as the code.** Reviewers can then ask for it.
2. **Draw less.** Two diagrams that are right beat ten that might be.
3. **Look at them on a fixed day.** Once every few months, ask somebody from the team whether each one is still true. Delete the ones that aren't, if nobody wants to fix them.
