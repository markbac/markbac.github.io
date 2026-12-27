---
title: Edge intelligence and processing
---

# Edge intelligence and processing

If you smell burning in the kitchen, you turn off the cooker. You don't write to head office to ask. But if you want to know whether your gas bill is higher than your neighbours', you need information from outside your own kitchen.

Connected systems divide the work in the same way. Some decisions belong close to where things happen. This is often called **edge computing**. Others need the wider picture.

## Three places to do the work

| Place | What it's good at | What it's bad at |
| --- | --- | --- |
| **On the device** | Reacting at once, saving power by sending less | Big calculations, comparing with others |
| **On the gateway** | Combining nearby devices, working without the internet | Seeing other sites |
| **In the web service** | Long histories, comparing many sites, heavy calculations | Quick reactions, working when the network is down |

[[CAPTION:Table]] Where work can be done, and what suits each place.

To choose, ask these questions about each job:

```mermaid
flowchart LR
    A{"Must it work with<br/>no connection?"} -->|Yes| B["Device or gateway"]
    A -->|No| C{"Is there too much<br/>data to send?"}
    C -->|Yes| B
    C -->|No| D{"Must the raw data<br/>stay private?"}
    D -->|Yes| B
    D -->|No| E["Web service"]
```

[[CAPTION:Figure]] When you have no reason to do the work locally, do it in the web service.

The web service is the usual choice for a practical reason: it is much easier to change. You can fix one service in an afternoon. Fixing 60 sensors means 60 updates.

## An example: listening to the pump

The pump in the park has a sensor that feels its vibration. A worn bearing shakes in a different way, long before the pump fails.

The sensor takes 10,000 measurements a second, at 2 bytes each. That's about 1.7 GB a day, which is far too much to send. But nobody needs it all. They want to know whether the pump sounds healthy.

```mermaid
flowchart LR
    A["1.7 GB a day<br/>Raw vibration"] --> B["Sensor works out<br/>a short summary"]
    B --> C["About 2 KB a day<br/>One summary an hour"]
    B -->|"Sounds wrong"| D["Alert, with a few<br/>seconds of raw data"]
```

[[CAPTION:Figure]] The sensor sends the answer, and keeps the raw data to itself.

Those few seconds of raw data matter. When the alert arrives, an engineer wants to see the evidence. If the device sends only "fault", nobody can tell whether to believe it.

## Start with the simplest thing that works

It is tempting to reach for artificial intelligence. Try these first, in order:

1. **A limit.** If the pump is hotter than 80 degrees, stop it.
1. **A limit that lasts.** If it stays above 70 degrees for five minutes, send an alert. This ignores brief jumps.
1. **An average.** Smooth out the noise, then compare today with last week.
1. **A sum made for the job.** For vibration, work out how strong the shaking is at the speeds that suggest a worn bearing.
1. **A trained model.** Use this when the pattern is real but nobody can write it down as a rule.

The early steps are easy to explain, test and correct. Many products never need the last one.

### If you do use a trained model

Small models can run even on a microcontroller. Before you choose one, make sure that you can answer these questions:

- **Do we have examples?** You need plenty of both kinds. Healthy pumps are easy to find. Failing ones are rare.
- **What does a mistake cost?** A false alarm wastes a visit. A missed fault wastes a pump. Decide which is worse, because reducing one often increases the other.
- **How will we know that it still works?** Pumps change with age, and so do the seasons. Keep checking its answers against what engineers find.
- **How will we update it?** A model is software. It needs a version number, a signature and a way back.

Don't let a model be the only thing between a fault and an injury. Keep a simple limit underneath it.

## Looking after a gateway

A gateway can do more than a sensor, because it is a small computer with mains power. That makes it useful, and it also makes it one more computer to look after.

- **Keep programs separate.** Containers, which package each program with what it needs, let you update one without disturbing the rest.
- **Protect the system files.** Make them read-only, and keep readings and settings in their own space. A power cut then does less damage.
- **Limit what each program can use.** One faulty program shouldn't fill the memory and stop the others.
- **Update the whole thing.** The operating system needs security fixes too, not only your own programs.

Then ask what happens when it breaks. In the park, one gateway serves 60 sensors. If it stops, the whole park goes quiet. The sensors should keep their readings until it returns, or a second gateway should take over. Choose the cheaper one that still meets the need.

The [edge computing primer](../../primers/edge-computing-for-iot.md) describes some common patterns.

## Before you decide

- [ ] For each job, we can say why it is done where it is.
- [ ] We tried a simple rule before anything clever.
- [ ] An alert comes with enough evidence to check it.
- [ ] We know what a false alarm costs, and what a missed fault costs.
- [ ] Safety limits work without the gateway, the network or a trained model.
- [ ] We know what the site does when the gateway fails.
