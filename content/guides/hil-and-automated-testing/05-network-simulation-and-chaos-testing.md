---
title: Network simulation and chaos testing
---

# Network simulation and chaos testing

A fire drill doesn't happen because someone expects a fire on Tuesday. It happens because a real fire is a bad time to discover that the back door is locked.

Your device needs fire drills too. In the real world, the signal drops, the battery sags and someone cuts through a cable. If you've only tested it on a good day, your customers will test it on the bad ones. Making things fail on purpose is sometimes called **chaos testing**, although a good drill is anything but chaotic.

## Plan each drill

1. **Decide what should happen.** "If the signal goes, keep watering and save the readings."
1. **Break one thing.** Turn off the signal.
1. **Watch.** Did it keep watering? Did it save the readings?
1. **Put it right.** Turn the signal back on.
1. **Check that it recovers by itself.** Did the readings arrive, once each and in the right order?

People often forget the last step. Many devices survive the failure and then never quite come back.

If you can't agree on step 1, stop there. You've found a gap in the design, which is worth more than the test.

## What to break

| Break this | Like real life when | It should |
| --- | --- | --- |
| The power, at any moment | Someone trips over the cable | Start again with its settings intact |
| The voltage, slowly | A battery gets old | Shut down tidily, not flicker on and off |
| The signal, completely | A mobile mast fails | Do its job, and save its readings |
| The signal, partly | A van parks in front | Keep trying, without flattening the battery |
| The reply, but not the message | A connection dies quietly | Notice, reconnect, and not report twice |
| A sensor | Water gets into it | Say so, and do something safe |
| The web service | You make a mistake | Wait, and return a few at a time |

[[CAPTION:Table]] Seven drills for a connected device.

Then try two together. The mast often fails *because* the power has gone.

## Cutting the power

If you only do one drill, do this one. The dangerous moment is while the box is saving something, and that lasts only for a few thousandths of a second. You won't hit it by pulling the plug a few times.

So let the bench do it, at random moments, all night. Suppose that a fault shows itself in one power cut out of every hundred:

```mermaid
xychart-beta
    title "Chance of finding a fault that needs 100 tries on average"
    x-axis ["10 cuts", "100 cuts", "500 cuts"]
    y-axis "Per cent" 0 --> 100
    bar [10, 63, 99]
```

[[CAPTION:Figure]] Ten power cuts prove very little. Five hundred are quite convincing.

If each cut and restart takes 40 seconds, then 500 of them take about five and a half hours. That fits in a night, and nobody has to stay.

Afterwards, check more than "it started". Are the settings right? Are any readings missing? Does it know that it lost power, and did it say so?

## Making the network worse

An office has a good network, so your device has probably never met a bad one. If its messages pass through a Linux computer on the way, that computer can spoil them:

```bash
# Delay every message by about a quarter of a second, and lose 15% of them
sudo tc qdisc add dev eth1 root netem delay 250ms 50ms loss 15%

# Put it back to normal
sudo tc qdisc del dev eth1 root
```

Use this on a test network, not on the one that your colleagues are using.

For the radio itself, put the device in a metal box that blocks outside signals. Then feed it a signal through a part that can make it weaker. You can take it from "next to the mast" to "under a car park" without leaving your chair.

Watch the battery as well as the messages. A device that shouts all night because nobody answers may pass every test and be flat by the weekend.

## Letting it run

Some faults need time, not violence. A little memory is lost each day, or a counter fills up after a month. Leave a few boxes running for weeks, doing ordinary work.

You can speed some of this up. Send a month of messages in a day, or start the counter just below its limit. But keep a few running at normal speed, because you can't hurry everything.

## From the bench to real life

Start on the bench, where nobody is relying on the device. Once it does well there, you can try some drills on your own devices in real places. Tell people first, choose a quiet time, and be ready to stop.

You don't need to break customers' devices to learn from them. Real life breaks some every day. When it does, find out what happened, and add that drill to the bench.

## Before you release

- [ ] For each drill, we agreed what should happen before we tried it.
- [ ] We have cut the power hundreds of times while it was busy.
- [ ] It does its main job with no connection.
- [ ] It recovers by itself, and no reading is lost or counted twice.
- [ ] A bad signal doesn't flatten the battery.
- [ ] A few boxes have run for weeks without help.
- [ ] Every failure that a customer had is now a drill.
