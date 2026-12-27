---
title: IoT fleet operations, telemetry and digital twins
---

# IoT fleet operations, telemetry and digital twins

If you keep one houseplant, you notice when it droops. If you run a garden centre, you can't look at every plant every day. You need watering times, labels, and a way to spot the bench that is going brown.

Connected devices are the same. With ten of them, you can know each one. With thousands, you need a system that joins them, updates them and tells you which ones need help. The whole group is called a **fleet**, and this guide is about looking after it.

It is for anyone who designs, runs or pays for connected products. You don't need to be a programmer.

## The example

The [Cyber security guide](../cybersecurity/index.md) follows a park watering controller, a box on a post that waters the flower beds. This guide joins its invented maker a few years later. There are now 5,000 boxes in 60 towns, and a team of six looks after them.

```mermaid
flowchart LR
    A["Join<br/>A new box connects"] --> B["Report<br/>Readings come in"]
    B --> C["Adjust<br/>Settings go out"]
    C --> D["Repair<br/>Software is updated"]
    D --> B
    B --> E["Leave<br/>Sold, scrapped<br/>or replaced"]
```

[[CAPTION:Figure]] The life of a device in a fleet. Most of it is spent in the loop.

## What each chapter covers

| Chapter | Question it answers |
| --- | --- |
| [Joining and leaving](01-zero-touch-device-onboarding.md) | How does a new device get started, and what happens at the end? |
| [Collecting readings](02-scalable-telemetry-ingestion.md) | How do we cope with messages from thousands of devices? |
| [Changing settings](03-digital-twins-and-state-reconciliation.md) | How do we change a device that may be asleep? |
| [Sending updates](04-fleet-scale-ota-campaigns.md) | How do we update everything without breaking everything? |
| [Knowing what's wrong](05-fleet-observability-and-remote-diagnostics.md) | How do we find the devices that need help? |

[[CAPTION:Table]] The chapters of this guide.

## Three ideas to keep in mind

1. **Design for the visit you don't make.** Sending someone to a device costs far more than sending it a message. Every fault that you can fix from your desk saves a journey.
1. **Rare things happen every day.** A fault that affects one device in a thousand sounds unlikely. In a fleet of 5,000, that's five unhappy customers.
1. **Silence is a message too.** A broken device often can't tell you that it is broken. Notice who has gone quiet.

## If you only have an hour

Read the last chapter, then ask your team one question: "Which of our devices stopped working yesterday?" If nobody can answer, start there.
