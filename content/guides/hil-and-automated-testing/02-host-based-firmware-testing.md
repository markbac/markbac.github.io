---
title: Host-based firmware testing
---

# Host-based firmware testing

A learner driver can practise the rules of the road at a kitchen table. They don't need a car to know what a red light means. Later they'll need one, but it would be a waste to learn everything in traffic.

Much of a device's software is like that. "Water for five minutes, unless the soil is already wet" is a rule. You can test it on a laptop, without the box, in less than a second. Engineers call this **host-based testing**, because it runs on the computer that you use for writing the software.

## Keep the rules apart from the wiring

This only works if the rules don't touch the electronics directly. Put a thin layer between them:

```mermaid
flowchart TB
    A["The rules<br/>When to water, and for how long"] --> B["A simple list of actions<br/>Open valve, read soil, get time"]
    B --> C["On the real box<br/>Works the real parts"]
    B --> D["On a laptop<br/>Works pretend parts"]
```

[[CAPTION:Figure]] The rules never know whether the parts are real.

The rules say "open the valve". On the box, that turns on a real switch. On the laptop, it just makes a note that the valve is open, and the test reads the note.

This has another benefit. When a chip goes out of production, you replace the bottom layer and leave the rules alone.

## What a test looks like

This one checks that the valve closes when the time is up:

```c
void test_valve_closes_when_time_is_up(void)
{
    start_watering(5);              /* five minutes */
    pretend_clock_advance(5);       /* five minutes pass at once */
    run_controller();

    TEST_ASSERT_FALSE(valve_is_open());
}
```

Nobody waits for five minutes. The clock is a pretend part too, so the test moves it forward. That is how you can test a whole year of watering, including the night when the clocks change, while the kettle boils.

A good test has a name that says what should happen. When it fails at two in the morning, the name may be all that anyone reads.

## Test the awkward cases

Most mistakes hide at the edges. For the watering time, try:

- 0 minutes, 1 minute and the longest time allowed
- a time that is too long, or less than nothing
- two orders that arrive together
- a soil sensor that doesn't answer
- a power cut halfway through
- midnight, the end of the month and 29 February

The sensor that doesn't answer is a good example of something that is hard to arrange with a real box, and easy with a pretend one. You simply tell it not to answer.

## Let the computer look for mistakes

Some mistakes in C, a language that is common in small devices, do their damage quietly. The software reads past the end of a list and picks up whatever comes next. The box carries on for hours, then does something strange.

On a laptop, you can ask the compiler to watch for this as the tests run:

```bash
gcc -fsanitize=address,undefined -g tests/*.c src/rules/*.c -o run_tests
./run_tests
```

If the software steps out of bounds, it stops at once and tells you the line. This takes a few minutes to set up, and it finds faults that could otherwise take weeks.

For anything that reads messages from outside, go one step further and use **fuzzing**. This feeds the software thousands of broken messages to see whether any of them upset it.

## How much is enough?

Tools can tell you how much of the software your tests have run. This is called **coverage**. It's useful for finding parts that nobody has tested.

It's a poor target, though. A test can run a line of code without checking that it did the right thing. If you demand 90%, you'll get 90%, but you may not get better tests. Look instead at what isn't covered, and ask whether it matters.

## What a laptop can't tell you

- **Speed.** A laptop is far faster than the box.
- **Space.** It has thousands of times as much memory.
- **Real parts.** The pretend sensor does what you *think* the real one does. If you've misunderstood it, the test will happily agree with you.

The last point catches people out. When the bench shows that a real part behaves differently, correct the pretend one as well.

## Before you move on

- [ ] The rules are separate from the electronics.
- [ ] The tests run on any laptop, in under a minute or two.
- [ ] We test the edges, and parts that don't answer.
- [ ] The clock is pretend, so no test has to wait.
- [ ] The compiler watches for memory mistakes while the tests run.
- [ ] The tests run by themselves on every change.
