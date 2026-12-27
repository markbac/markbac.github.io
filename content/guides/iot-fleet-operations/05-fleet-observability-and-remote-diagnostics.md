---
title: Fleet observability and remote diagnostics
---

# Fleet observability and remote diagnostics

A doctor doesn't wait for you to collapse. They check your pulse, your weight and your blood pressure, and compare them with last year. A small change, seen early, is much easier to treat.

You can't visit 5,000 boxes, but you can ask each one for its pulse. This chapter is about what to ask, and how to use the answers. Engineers call it **observability**: being able to tell what's happening inside something from what it tells you.

## Start with one number

Most fleets have a hundred charts. Start with the question that your customers would ask: **is it doing its job?**

For the park, that is "How many boxes watered the beds when they should have?" If the answer is 4,970 out of 5,000, you know that 30 people may be about to ring. It is better than any chart of memory or signal strength, because it measures the thing that people paid for.

Everything else in this chapter helps you explain that number when it falls.

## What to ask each device

| Ask for | It warns you about |
| --- | --- |
| Battery level | Visits you need to plan |
| Signal strength | Boxes that will soon drop out |
| Time since it last restarted, and why | Crashes and power problems |
| Free memory | A slow leak that ends in a crash |
| Failed connections | Network trouble, or a certificate about to run out |
| Software version | Boxes that missed an update |

[[CAPTION:Table]] Six health checks. Together they take only a few bytes.

Send them with the normal readings, so that they cost very little. Don't add more just because you can. For each one, ask, "What would we do if this changed?"

## Notice who has gone quiet

A dead box sends no error. It simply stops. If your charts only show the messages that arrive, the average may even improve when the worst boxes die.

So keep a list of who *should* have reported, and compare. For a box that reports every hour:

| Not heard from for | Probably | Do |
| --- | --- | --- |
| 2 hours | A lost message or two | Nothing |
| A day | Poor signal, or a local power cut | Check whether its neighbours are quiet too |
| 3 days | Something is wrong | Tell the customer before they tell you |

[[CAPTION:Table]] Silence means different things as it goes on. Choose times that suit your own product.

## Look for patterns

One faulty box is a repair. Forty with the same fault are a clue. When something goes wrong, ask what the boxes have in common:

```mermaid
flowchart TB
    A["40 boxes keep restarting.<br/>What do they share?"]
    A --> C["Same software?<br/>Look at the last update"]
    A --> D["Same factory batch?<br/>Look at a part"]
    A --> E["Same town?<br/>Look at the network"]
    A --> F["Same weather?<br/>Look for heat or damp"]
```

[[CAPTION:Figure]] The thing that they share often points to the cause.

To do this, you need more than readings. Record each device's model, factory batch, software version and location. It's dull information until the day you need it.

Compare like with like, too. A battery at 60% is fine after four years and alarming after four weeks. The most useful question is often "Which boxes are different from others like them?"

## Alarms that people trust

If an alarm goes off every night for nothing, people learn to sleep through it. Then the real one comes.

- **Only wake someone if they need to act now.** Everything else can wait for the morning list.
- **Say what to do.** "Box 212 is low on battery. Visit within two weeks" beats "Voltage threshold exceeded".
- **Group them.** If a network fails, send one alarm about the network, not 800 about the boxes.
- **Clear them out.** Each month, look at the alarms that nobody acted on. Change them or delete them.

## Finding out more from a distance

When one box is misbehaving, you need more detail than usual. Build these in before you launch:

1. **A crash note.** The box saves what it was doing when it failed, and sends the note after it restarts. [Storage and resilience](../iot-endpoint-and-gateway-architecture/04-edge-storage-and-local-resilience.md) covers what to put in it.
1. **More detail on request.** You can ask one box to report more often for a day. It must go back to normal by itself, or you'll flatten its battery.
1. **A self-test.** The box checks its own valve, sensors and signal, and tells you the results.
1. **A safe restart.** It won't cure the fault, but it may keep the customer going while you look for it.

Keep the files that match every released version, so that you can turn a crash note into a line of code. Without them, the note is only a string of numbers.

Take care with all of this. Remote access is useful to attackers as well. Limit who can use it, and record each time. Tell customers what you can see.

## Learn from what you find

At the end of each month, look at the faults that led to a visit. For each one, ask:

- Could we have seen it coming?
- Could we have fixed it from here?
- What would stop it from happening to anyone else?

One good answer a month makes the fleet steadily easier to look after. That's how a team of six can care for 5,000 boxes.

## Before you launch

- [ ] We have one number that says whether the product is doing its job.
- [ ] We can list the devices that have gone quiet.
- [ ] We can group devices by model, batch, version and place.
- [ ] Every alarm tells someone what to do.
- [ ] After a crash, we can find the line of code without visiting.
- [ ] Extra reporting switches itself off.
