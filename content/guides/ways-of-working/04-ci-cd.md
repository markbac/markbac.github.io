---
title: Continuous integration and delivery
---

# Continuous integration and delivery

If you wash up after every meal, it takes five minutes. If you leave it for a month, you need a day and strong gloves.

Putting changes together works the same way. When six people work apart for a month and then join up their work, nothing fits. When they join it up every day, there's very little to sort out.

Doing this every day, with a computer to check the result, is called **continuous integration**. Keeping the product ready to release at any time is called **continuous delivery**. You'll often see them written together as CI/CD.

## What happens to a change

```mermaid
flowchart LR
    A["Someone makes<br/>a small change"] --> B["The computer builds it<br/>and runs quick tests"]
    B --> C["Another person<br/>looks at it"]
    C --> D["It joins<br/>everyone's work"]
    D --> E["Longer tests run"]
    E --> F["Ready to release"]
    B -->|"Something failed"| A
```

[[CAPTION:Figure]] The computer checks first, so that people can spend their time on what computers miss.

This line of steps is called a **pipeline**. Nobody has to remember it, and nobody can skip it on a busy Friday.

## What to check, and when

Put the quick checks first. If something is wrong, you want to know while you still remember what you did.

| When | Check | Aim for |
| --- | --- | --- |
| Every change | It builds, the quick tests pass, and there are no obvious mistakes | A few minutes |
| When it joins the rest | The parts work together | Under half an hour |
| Every night | Slow tests, and tests on real equipment | By the morning |
| Before a release | A last look by a person | As long as it needs |

[[CAPTION:Table]] Quick checks often, slow checks less often.

It isn't only for software. The park team's pipeline also checks that the box's circuit board follows the maker's rules, and that the links in the instructions still work. Whatever you check by hand each time, ask whether a computer could do it.

The [testing guide](../hil-and-automated-testing/index.md) says more about tests on real equipment.

## When it goes red

Most tools show a red mark when a check fails. Treat it as you would a smoke alarm. Stop, look, and put it right before you add anything else.

If you can't mend it in a few minutes, take the change out. The rest of the team can carry on, and you can look at it calmly.

Some tests fail for no reason and pass when you try again. They do real harm. After a few weeks, everyone presses "try again" without looking, and one day it's a real fault. Repair the test, or remove it.

## Releasing without fear

If releasing is frightening, people put it off. The next release is then bigger, and more frightening. The way out feels wrong at first: release more often, with less in each one.

It helps if you can:

- **release it to a few people first,** and widen it if all is well
- **go back quickly** to the version that worked
- **switch a feature off** without a new release
- **tell which version is running,** and exactly what went into it

Practise going back on a quiet day. A way back that nobody has tried is only a hope.

Some things are hard to call back. An update to a box on a post is one, because someone may have to drive there if it goes wrong. For those, go more slowly and test more first. The [fleet guide](../iot-fleet-operations/04-fleet-scale-ota-campaigns.md) covers this.

## Getting started

You don't need all of this at once.

1. Have the computer build the product on every change.
1. Add one test that matters.
1. Stop changes from joining if that test fails.
1. Each time a fault gets through, add a check that would have caught it.
1. When it all feels dull, let the computer do the release as well.

Look after the pipeline as you do the product. If it takes an hour, people will find ways round it. Keep passwords and keys out of it, in a store that's made for them.

The [CI/CD primer](../../primers/cicd-pipelines.md) goes further into the tools, and the [Git guide](../git/02-branching-strategies.md) explains how to share changes.

## Before you move on

- [ ] Everyone's work is joined up at least once a day.
- [ ] A failed quick check shows up within a few minutes.
- [ ] We put a red mark right before we do anything else.
- [ ] No test fails for no reason.
- [ ] We have practised going back to the last version.
- [ ] We can say exactly what is in the version that people are using.
