---
title: IoT device architecture principles
---

# IoT device architecture principles

A connected device goes into somebody's wall, field or factory, and has to work there for years. You can't sit next to it. Every visit costs money, and there may be thousands of them.

These 47 principles are about the whole product: hardware, software, security, the factory, the installer and the day it's thrown away. Each says what to do, why, and how to check it.

They go with the [software architecture principles](software-architecture-principles.md), which are for any kind of software.

```mermaid
flowchart LR
    A["Safe<br/>1 to 5"] --> B["Secure<br/>6 to 13"]
    B --> C["Lasting<br/>14 to 16"]
    C --> D["Worth making<br/>17 to 20"]
    D --> E["Updatable<br/>21 to 34"]
    E --> F["Well written<br/>35 to 43"]
    F --> G["Fit for people<br/>44 to 47"]
```

[[CAPTION:Figure]] The seven groups.

## How much of this do I need?

It depends on what can go wrong. Decide which tier your device is in first.

| Tier | What it is | For example |
| --- | --- | --- |
| **1. Simple** | Nothing it does is regulated, and it can't hurt anybody | A room sensor, an asset tag |
| **2. Regulated** | Some of what it does must be certified | A meter, a certified detector |
| **3. Can cause harm** | It can hurt people or cut off something they need | A valve, a lock, a heater control |

[[CAPTION:Table]] Three tiers. Each also needs what the one above it needs.

Most principles are for everyone. Where one isn't, it says so. A tier 1 device can often use a simpler answer, but it still needs an answer.

**If you're just starting,** do these first: 2, 6, 8, 9, 14, 20, 21 and 27. They shape the hardware, so they're very hard to add later.

## Safe, whatever happens

### Principle 1: Keep the critical part apart

*Tiers 2 and 3.* Put anything regulated or dangerous in its own processor or its own protected memory. Screens, radios and reports go somewhere else. Then you can update those without having the critical part certified again, and a bug in them can't reach it.

In tier 1, do a smaller version of this for whatever matters most, such as your calibration.

**Check:** change the ordinary software. Is the critical part exactly the same as before?

### Principle 2: Work without the network

Networks fail for days. The device must carry on with its main job, remember what it measured, and catch up later. In tier 3, it must also act on a danger by itself. Never wait for a server to close a valve.

**Check:** disconnect it for as long as you say it can cope. Is anything lost, or slower to react? See [offline storage](iot-edge-offline-storage.md).

### Principle 3: Know what time it is

If records have times, those times must be right, even when there's no network. Time from a network can be wrong or faked. Keep a good clock in the device, correct it in small steps, and never let time go backwards without a record of it. In tiers 2 and 3, log every change to the clock.

**Check:** measure how far the clock drifts, both hot and cold.

### Principle 4: Control remote control

*Tier 3, and any device that takes dangerous commands.* If somebody can switch things off from far away, so can an attacker, or a mistake in a script. Every command needs its own permission that can't be used twice. Limit how many are accepted, in the device as well as on the server. Record who did what. Think about switching back on too, because that can be the dangerous part.

**Check:** pretend that your server has been taken over. How much harm could it do in ten minutes?

### Principle 5: Safe when it's dead

*Tier 3.* When the power fails or the software crashes, the hardware alone must go to the safe state. A valve closes with a spring, not with a line of code. Write down what "safe" is, because it isn't always "off".

**Check:** hold the processor in reset, load broken software, and remove the power. Is it safe each time?

## Secure from the start

### Principle 6: Assume that somebody has it on their desk

An attacker can buy your device and take it apart. Keep keys in hardware that's made for it, and turn off debug access before it ships. If opening the case matters, detect it. In tier 1, a processor with secure boot and protected keys may be enough, without a separate security chip.

**Check:** give one to somebody skilled, and pay them to get the keys out.

### Principle 7: Speak a standard language

Use an open standard for your data, such as LwM2M or OPC UA, and keep it separate from the radio. Radios change faster than products do. If you keep them apart, you can change one and leave the other.

**Check:** change the radio. Did anything above it have to change?

### Principle 8: Give each device its own identity in the factory

Do it automatically, with no person handling secret keys. The best way is for the device to make its own key, which never leaves it. Never share one key between devices, because then one stolen device opens them all.

**Check:** could anybody at the factory copy a key? See [provisioning and factory test](device-serialisation-and-factory-test.md).

### Principle 9: Check each step while starting

The first code to run can't be changed, and it checks the next piece before running it. That one checks the next, and so on. Without this, somebody can replace the software, and all your other protection goes with it.

**Check:** damage each piece in turn. The device should refuse to run it.

### Principle 10: Let yourself see in, and nobody else

You need to know about battery, signal and errors without a visit. But every way in is a way in for others too. Protect the service port with proper sign-in, encrypt what you send, and never write passwords or keys in a log.

**Check:** read a day of logs as if you were an attacker.

### Principle 11: Be able to change the locks

Keys leak, and methods that are strong today get weak. A device that lives for fifteen years will need new ones, probably including the kind that quantum computers can't break. Make it possible to replace keys and algorithms by update, and leave room for them. In tiers 2 and 3, trust more than one key, so that you can change over safely.

**Check:** practise replacing a key before you need to.

### Principle 12: Know what's inside

Keep a list of every piece of software and hardware in each release, including what you bought in. When a weakness is announced, you want to know in minutes whether you have it. Build the list automatically. The EU's [Cyber Resilience Act](https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act) will require it for many products.

**Check:** pick a library. Which devices have it, and in which version?

### Principle 13: Collect less

Small details can say a lot about people: when they're at home, when they sleep. Take only what you need, keep it only as long as you need it, and send totals if totals will do. Data that you never collected can't leak.

**Check:** draw where personal data goes. For each place, ask why it's there.

## Lasting for years

### Principle 14: Budget the power

For a battery device, work out the power use before you design it, and measure it in every release. Sleep is the normal state. Wake up, do the job and go back.

**Check:** compare the budget with what you measure. See [battery budgeting](iot-battery-budgeting.md).

### Principle 15: Build it for where it lives

Heat, cold, water, dust, sun, salt, cleaning products, lightning. Find out what's there and choose the case, the coating and the protection for it. Places with explosive gas have strict rules of their own, and you need to know about those on the first day.

**Check:** test in the real conditions. Do it again when you change a part that protects something.

### Principle 16: Don't let the radio disturb the rest

A radio is a noisy neighbour for a sensitive measurement on the same small board. It's a common fault and hard to find, because each half works perfectly by itself. Keep them apart in the layout, with proper shielding and grounding.

**Check:** measure while the radio is sending at full power.

## Worth making

### Principle 17: Count the whole cost

Saving 20p on a part looks good until it fails, because one visit costs more than many devices. Compare designs over their whole life, including failures, repairs and visits.

**Check:** does each saving on parts come with an estimate of what it does to failures?

### Principle 18: Plan for parts to disappear

Chips made for phones may only be sold for a few years. You may build your product for ten and support it for twenty. Ask suppliers how long they'll make each part, use parts with a second source where you can, and keep hardware details in one layer of the software.

**Check:** once per generation, get your software running on a different chip.

### Principle 19: Make the radio replaceable

Mobile networks get switched off, and new ones arrive. If the radio is a module with a simple connection, you can change it without redesigning the product. It shouldn't have access to the critical part or to the keys.

**Check:** swap it on a running device. Does the main job carry on?

### Principle 20: Design it to be tested

The factory needs to check every device quickly, before debug access is turned off. That takes test points, built-in tests and a planned order. Keep the results for each serial number.

**Check:** which faults would the factory miss? Look at every early failure and ask why it got through.

## Updatable and dependable

### Principle 21: Updates that can't break it

Keep two copies of the software. Write the new one next to the old one, check its signature, and then switch over. If the new one doesn't start or can't connect, go back by itself. A device that dies during an update needs a visit, and an update goes to all of them.

**Check:** pull the power at every stage. Try an update that doesn't start, and one that can't connect.

### Principle 22: Update a few first

Send it to your own devices, then to a small mixed group, then to more. Move on when the numbers are good, not when the calendar says so. Stop automatically when they aren't. Decide beforehand who may stop it.

**Check:** send out a version that's broken on purpose, in a test group. Does the rollout stop?

### Principle 23: Treat settings like software

A wrong setting can break as many devices as a wrong program. Give settings versions, check them in the device, apply them all at once, and be able to go back. Refuse values that make no sense, even when they come from your own server.

**Check:** send nonsense. Does the device refuse it?

### Principle 24: One program for all models

Don't copy the code for each model. Use one, with switches for the differences, and a list of which combinations have been tested. Every temporary switch needs an owner and a date when it goes.

**Check:** is there a combination in use that's never been tested?

### Principle 25: Small updates that can continue

On a slow network, a full update can take hours and use a lot of battery. Send only what changed, in small numbered pieces, and carry on from the last good one after a break.

**Check:** interrupt a download twenty times. Does it finish without starting again?

### Principle 26: Don't wear out the memory

Flash memory can only be erased so many times. Work out how often you'll do it over the whole life of the product, and stay far below the limit. Planning to use no more than a fifth of it is a sensible start. Collect small writes, and do them together.

**Check:** do the sum again whenever you change how much you log.

### Principle 27: Survive losing power at any moment

Never write over the only good copy. Write a new one, check it, and then switch. Use this for counters, positions, settings and anything else that you can't lose.

**Check:** cut the power thousands of times at random moments, automatically. The data must always be either the old or the new, and never a mixture.

### Principle 28: Remember why it crashed

Before restarting, save the reason, the place in the code and what was running. Send it when you're connected again. Without this, all you know is that it restarts sometimes.

**Check:** crash it on purpose. Can you find the line of code?

### Principle 29: Decide on memory when you build

Asking for memory while running is fine on a computer that restarts now and then. On a device that runs for years, the memory slowly breaks up into pieces, and one day there isn't enough. Give everything its space at the start, and watch over each task with a watchdog.

**Check:** run it for weeks. Does the memory use stay level?

### Principle 30: Know how long things take

If something must react in time, find out the worst case, not the average. Write down the limit and how close you are. This matters most in tier 3.

**Check:** measure again whenever that code changes.

### Principle 31: Build in layers

Hardware at the bottom, services in the middle, your product on top. Each only uses the one below, through an agreed set of functions. Shortcuts seem harmless, and after three years you can't change anything.

**Check:** let the build fail when somebody goes round a layer.

### Principle 32: Test without the hardware

Keep the rules of your product apart from the chip, so that they run on an ordinary computer. Then you can run thousands of tests on every change. You still need tests on real devices, but far fewer.

**Check:** how much of your logic is tested before anybody picks up a board?

### Principle 33: Old and new must work together

During an update, some devices have the new version and some the old. Others were switched off and come back a year later. Add things, and don't change them. Say how many old versions you support, and test each.

**Check:** run your server with the oldest version that you support.

### Principle 34: One clear set of versions

Software, hardware, settings and protocol each have a version. Make them easy to read together, and keep a list of which combinations work. Refuse an update that would make one that doesn't.

**Check:** can you ask any device what it is, and know at once whether that's supported?

## Well written

### Principle 35: Avoid memory mistakes

Many serious security holes come from reading or writing outside the right memory. Code that handles data from outside is the most exposed. For new code of that kind, consider a language that prevents this, such as Rust. If you use C, turn on every protection that the compiler has, and test hard.

In tiers 2 and 3, the critical part may have to stay in C, because its certificate depends on it.

**Check:** which code reads data from outside, and what protects it?

### Principle 36: No warnings

Turn on the strict warnings, add a static analysis tool, and accept nothing new. If there are already 200 warnings, nobody will notice the one that matters.

**Check:** has anybody quietly turned one off?

### Principle 37: Follow a safety standard where it counts

*The critical part in tiers 2 and 3.* Use [MISRA C](misra-c.md) or something like it, check it automatically, and write down every exception with its reason.

**Check:** read the exceptions once for each big release. Are the reasons still true?

### Principle 38: Don't trust any input

Check the size, the type and the range of everything that arrives, including from your own sensors and your own server. Give every loop and every wait a limit.

**Check:** test each function with wrong values, and not only the right ones.

### Principle 39: Plan how it fails

Agree on a few levels for the whole device, so that every part reacts in the same way:

| Level | For example | What it does |
| --- | --- | --- |
| **Passing** | One bad reading | Try again |
| **Reduced** | A sensor has stopped | Carry on without it, and report it |
| **Critical** | It can't do its main job safely | Go to the safe state, and raise an alarm |

[[CAPTION:Table]] Three levels of failure are enough for most devices.

Decide what happens when a queue is full, too: drop the oldest, or refuse the newest. Never wait for ever.

**Check:** cause one failure of each level. Did the device do what the table says?

### Principle 40: Throw rubbish at it

Fuzzing tools make millions of broken messages and look for one that crashes your code. They find things that no person would think of. Run them on everything that reads data from outside, with the compiler's memory checks turned on.

**Check:** never release with a known crash.

### Principle 41: Keep functions simple

If a function has many branches, nobody can test or understand all of it. Let a tool measure it, and look again at anything with more than about 10 to 15 paths. In the critical part, test nearly every branch. 90% is a common target.

**Check:** which five functions are the most complicated, and are they the ones with the most bugs?

### Principle 42: Give each part only what it needs

The code for the radio is large, and often somebody else wrote it. It shouldn't be able to reach the keys or the critical part. Many processors can enforce this in hardware, so use it.

**Check:** try to break the rule from inside the radio code. The hardware should stop you.

### Principle 43: Build the same thing twice

The same source should always give exactly the same file. Then you can prove that what you shipped came from the code that you reviewed. Fix the versions of all your tools, and keep dates and folder names out of the result.

**Check:** build a release again on another computer. Are the files identical?

## Fit for people and the planet

### Principle 44: Have the right papers

Radio, safety and interference rules differ between countries. Some products need more. Keep a list of which hardware and software is approved for which country. Before each change, ask whether it affects an approval.

**Check:** pick a device that you sold last year. Can you find its certificates?

### Principle 45: Make it easy to install

The installer is in a dark cupboard, in a hurry, with gloves on. Make connectors that only fit the right way. Show clearly that it's working. Don't need an internet connection to set it up.

**Check:** watch people who've never seen it install it, and don't help them.

### Principle 46: Make it usable by everyone

Some people can't see the screen, hear the alarm or use a phone app. Give important messages in more than one way: light, sound and text. A safety warning must work without a phone and without the internet.

**Check:** test with the network off, and with people who have different needs.

### Principle 47: Plan its last day

An old device still holds keys and perhaps personal data. Make it easy to erase, even without a network, and remove it from your server. Make it possible to take apart and recycle. In many countries there are laws about this.

**Check:** take one out of use, sell it to a colleague, and see what they can find.

## Using this in a review

Don't read out all 47. Before the meeting, agree on the tier. Then ask the team for the five that worry them most, and talk about those.

For the rest, a short table is enough: the principle, "yes", "no" or "not for us", and where to see the proof. A "no" with a good reason is fine. Write it down as a [decision](../guides/decision-records.md), and say when you'll look at it again.

Words that you don't know are probably in the [glossary](../glossary/index.md).
