---
title: Secure firmware updates and OTA
---

# Secure firmware updates and OTA

A car recall is slow and expensive, because each car has to come back to a garage. A connected product can be repaired where it stands. That is a great strength, and also a great risk, because whoever controls the repair controls every device you have sold.

So an update system has two jobs. It must always be able to deliver a repair, and it must never deliver anything else.

This chapter covers keeping updates safe. For how to run a large rollout, see [fleet-scale update campaigns](../iot-fleet-operations/04-fleet-scale-ota-campaigns.md).

## What could go wrong?

| Problem | Defence |
| --- | --- |
| Someone sends false software | The device checks a signature |
| The power fails halfway through | The old version stays until the new one works |
| The new version starts but can't connect | The device goes back by itself |
| Someone sends an old version with a known weakness | The device refuses to go backwards |
| A genuine update has a serious fault | Send it to a few devices first |
| Someone steals the signing key | Guard it well, and plan how to replace it |

[[CAPTION:Table]] Six problems, and the defence against each.

## Sign every update

A signature shows two things: who made the update, and that nobody has changed it since. The device holds a public key that can check signatures but can't create them. So nobody can learn how to sign an update by taking a device apart.

Check the signature **on the device**, before installing. A protected download is not enough, because it only shows that the file came from your server. If someone breaks into the server, they can put a bad file there.

Check, too, that the update is meant for this model. Genuine software for the wrong product can break a device just as thoroughly.

### Look after the signing key

The private signing key is the most valuable secret you have. Someone who steals it can write software that all of your devices will trust.

- Keep it in a device or service made for the purpose, not in a file on a laptop or a build server.
- Limit who can ask for a signature, and keep a record of each one.
- Use a different key for test versions, and make sure finished products refuse it.
- Put a second key in the device from the start, so that you can stop using the first.

## Never leave the device without working software

Keep two copies of the software. The device runs one while it downloads the next into the other space. If the power fails, the running copy is untouched.

```mermaid
flowchart TD
    A["Running version 1"] --> B["Download version 2<br/>into the spare space"]
    B --> C{"Signed by us, for this<br/>model, and not too old?"}
    C -->|No| A
    C -->|Yes| D["Restart and try version 2"]
    D --> E{"Does it work<br/>and connect?"}
    E -->|Yes| F["Keep version 2"]
    E -->|"No, or no answer in time"| G["Go back to version 1"]
```

[[CAPTION:Figure]] A safe update. The device always has a version that is known to work.

The last decision matters most. The new version starts on trial, and it must prove itself before the device keeps it. A good test asks:

1. Did all the parts start?
1. Can it still do its main job?
1. Can it reach the service **and ask for another update**?

The third point is easy to miss. If a new version does everything except update itself, you can never repair it.

If the software freezes, it can't decide to go back. A **watchdog** can. This is a separate timer that restarts the device when the software stops responding. See the [watchdog timers primer](../../primers/watchdog-timers.md).

### If there is no room for two copies

Two copies need more memory. Some devices keep a small recovery program instead, whose only job is to fetch new software. It costs less, but the device can't do its normal work while it recovers.

## Don't let it go backwards

Suppose version 5 had a serious weakness and version 6 fixed it. Version 5 is still genuinely signed by you. If an attacker can put it back, the weakness returns.

The answer is a **minimum version** that is stored where it can't be lowered. The device refuses anything older.

There is a catch. Once you raise the minimum, you can't go back either, even if the new version turns out to have a different fault. So:

- raise it only when a release fixes a security weakness, not every time
- raise it only after the new version has proved itself on the device
- wait until the rollout has settled before you raise it everywhere

## Send it to a few devices first

Tests won't find everything. Real devices have old batteries, weak signals and settings that nobody expected.

Start with your own devices, then a small group, and then more. Before you start, write down what would make you stop. It is much harder to decide fairly halfway through, when everyone wants to finish.

For the park, the plan might be:

| Step | Boxes | Wait | Stop if |
| --- | --- | --- | --- |
| Our own test boxes | 5 | 2 days | Anything fails |
| One park | 20 | 1 week | Any box stops reporting |
| Several parks | 100 | 1 week | More than 1 box goes back to the old version |
| Everywhere | 400 | | More than 2 boxes go back to the old version |

[[CAPTION:Table]] An example rollout plan. Choose numbers that suit your own product.

Make stopping automatic if you can. An update can reach a lot of devices while people are asleep.

## When a weakness is found

Sooner or later, it will happen. Practise before you need it:

1. **Know what is affected.** Keep a list of the parts in each version, so that you can search it.
1. **Decide how urgent it is.** Can it be used from far away? Is somebody using it already?
1. **Release the repair.** Use the normal route, only faster. A shortcut that you have never tested is a new risk.
1. **Tell people.** Customers, and sometimes the authorities, need to know. The [next chapter](05-standards-and-compliance.md) covers the legal duties.
1. **Check who has it.** Find the devices that have not updated, and find out why.

## Before you launch

- [ ] The device refuses an update that is unsigned, changed or meant for another model.
- [ ] We have cut the power at many points during an update, and the device recovered each time.
- [ ] A new version that can't connect goes back by itself.
- [ ] The device refuses an old version with a known weakness.
- [ ] We know who can sign an update, and what we would do if the key were stolen.
- [ ] We have updated a device from the oldest version still in use.
