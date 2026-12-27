---
title: HIL bench design and automation
---

# HIL bench design and automation

A furniture shop may have a machine that sits on a chair. It sits down and gets up again, thousands of times, all through the night. Nobody would do that job by hand, and nobody would do it the same way every time.

A **test bench** does this for a connected device. A computer switches the power on, pretends to be the sensors, watches what the device does and writes down the result. Engineers call it **hardware-in-the-loop** testing, or HIL, because the real hardware is part of the test.

## What a bench looks like

```mermaid
flowchart LR
    A["Computer<br/>Runs the tests"] --> B["Power supply<br/>Acts as the battery"]
    A --> C["Switches<br/>Act as sensors<br/>and buttons"]
    B --> D["The real box"]
    C --> D
    D --> E["Meters<br/>Watch the valve<br/>and the power"]
    E --> A
```

[[CAPTION:Figure]] The computer controls everything around the box, and watches what it does.

The computer also needs a way to put new software on the box and to read its messages.

## Start small

You don't need an expensive rack. Build it in steps, and stop when the next step isn't worth the money.

| Step | You add | Now you can check |
| --- | --- | --- |
| 1 | A computer, a box and a cable | It accepts new software and starts |
| 2 | A switch on its power | It recovers from power cuts |
| 3 | A power supply that measures | It isn't using too much power |
| 4 | Pretend sensors, and a meter on the valve | It does its job |
| 5 | A metal box and a radio control | It copes with a weak signal |

[[CAPTION:Table]] A bench can grow one step at a time.

Step 2 costs very little and finds a surprising number of faults. Many teams never get past step 3, and they still catch most of what matters to them.

## What a bench test looks like

This one checks that the box really does sleep:

```python
def test_box_uses_little_power_asleep(bench):
    bench.power_on()
    bench.wait_until_asleep(timeout_seconds=60)

    current = bench.average_current_microamps(seconds=30)

    assert current < 10, f"Used {current} microamps while asleep"
```

It's short because the details are kept elsewhere. `bench` knows how to talk to the power supply. If you buy a different one, you change that part and leave the tests alone.

This test is worth having because the fault is invisible. If someone leaves a sensor switched on, the box works perfectly. It just needs a new battery after three months instead of five years. See [power and batteries](../iot-endpoint-and-gateway-architecture/03-power-architecture-and-duty-cycling.md).

## Tests that people trust

Real equipment is less tidy than a laptop. Cables work loose, and a test may pass nine times and fail the tenth. If people learn to press "run again", the bench has stopped being useful.

- **Start from the same place every time.** Turn the power off, load the software and set everything to normal.
- **Wait for a sign, not for a time.** "Wait until it says it's ready" is better than "wait five seconds".
- **Test the bench as well.** Keep a box that is known to be good. If that one fails, the fault is in the bench.
- **Keep the evidence.** Save the messages and the power readings, so that a failure at night can be understood in the morning.
- **Deal with a doubtful test at once.** Repair it, or take it out until someone can.

## Sharing it

A laptop test can run anywhere. A bench is one thing in one room, so protect its time.

```mermaid
flowchart LR
    A["A change<br/>is ready"] --> B["Laptop and<br/>simulator tests"]
    B -->|Pass| C["Short bench test<br/>About 5 minutes"]
    C -->|Pass| D["Accept<br/>the change"]
    D --> E["Long bench tests<br/>Every night"]
    B -->|Fail| F["Fix it first"]
    C -->|Fail| F
```

[[CAPTION:Figure]] Only changes that pass the quick tests get time on the bench.

Give someone the job of looking after it. A bench that belongs to everybody is soon broken by somebody. When people start to queue, a second simple bench is often better than a cleverer first one.

## Use real boxes

Test the version that you sell, not only the engineer's development board. The two can behave quite differently.

If you can, use several. One box might be unusually good. Include the oldest version that customers still have, because it has to run your new software too.

## Before you move on

- [ ] A test can load software, turn the box on and check that it starts, with nobody in the room.
- [ ] We measure the power that it uses, both asleep and awake.
- [ ] Every test starts from the same place.
- [ ] We keep a good box for checking the bench itself.
- [ ] Failures leave enough evidence to explain them.
- [ ] Someone is responsible for the bench.
