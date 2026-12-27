---
title: System context diagrams (level 1)
---

# System context diagrams (level 1)

A context diagram shows your system as one box, or a few, and everything that it touches. It answers three questions. Who uses it? What does it depend on? What isn't our job?

It's the diagram to draw first, and the one to show to people who aren't technical.

## The example

```plantuml
@startuml
!include <C4/C4_Context>

Person(resident, "Resident", "Wants to know if the air at home is healthy")
Person(installer, "Installer", "Sets up the sensor and checks that it works")

Enterprise_Boundary(product, "Our product") {
    System(sensor, "Air sensor", "Measures temperature, humidity and air quality")
    System(cloud, "Cloud service", "Stores readings, sends alerts and updates the sensors")
}

System_Ext(hub, "Home hub", "Runs the heating and the fans")
System_Ext(weather, "Weather service", "Knows what it's like outside")
System_Ext(push, "Phone notifications", "Delivers messages to phones")

Rel(installer, sensor, "Sets up", "Bluetooth")
Rel(sensor, cloud, "Sends readings", "MQTT over TLS")
Rel(sensor, hub, "Sends readings", "Matter")
Rel(resident, cloud, "Sees charts, changes settings", "phone app, HTTPS")
Rel(cloud, weather, "Asks for outdoor conditions", "HTTPS")
Rel(cloud, push, "Sends alerts", "HTTPS")
Rel(push, resident, "Shows alerts")
@enduml
```

[[CAPTION:Figure]] The air sensor and everything around it.

You can learn a lot from this one picture. If the internet goes down, the hub still gets readings, because that arrow doesn't pass through the cloud. If the weather service goes away, only one thing is lost.

## How to draw one

1. **Put your system in the middle.** Give it a name that people use, and one sentence.
2. **Add the people.** Give each a role and a reason. If two people do different things, draw two: a resident and an installer need different access.
3. **Add the systems you depend on, and those that depend on you.** Include the dull ones, such as sign-in and notifications.
4. **Label every arrow.** Say what happens and how.
5. **Show it to somebody who's new.** Every question they ask is something to fix.

## One box or two?

For a connected product, it usually helps to draw the device and the cloud service as two boxes. They're built by different people, they're released at different times, and they lose contact with each other. The arrow between them is the most important one in the picture.

If your readers only care about the product as a whole, one box is fine.

## Mistakes to avoid

- **Only drawing your half.** Firmware teams leave out the cloud, and cloud teams leave out the device. The problems are in between.
- **Going inside.** If there's a database in the picture, you've started on level 2.
- **Forgetting what happens offline.** If something must work without the internet, there should be an arrow that doesn't go through the cloud.
- **Hiding what isn't yours.** People need to see where your work stops.

Next: [container diagrams](04-container-diagrams.md).
