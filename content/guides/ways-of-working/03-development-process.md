---
title: The development process, end to end
---

# The development process, end to end

If you've ever had a kitchen fitted, you know how it goes. You talk about what you want. Someone measures and draws it. You look at the drawing and change your mind about the sink. Then they build it, and you both check that the drawers open.

Making a product follows the same path. The names change from one company to the next, but the questions don't.

## From an idea to something people use

```mermaid
flowchart LR
    A["1. Understand<br/>What's the problem?"] --> B["2. Shape<br/>What will we make?"]
    B --> C["3. Build<br/>in small pieces"]
    C --> D["4. Check<br/>Does it work?"]
    D --> E["5. Release<br/>a few at a time"]
    E --> F["6. Learn<br/>Did it help?"]
    F --> A
    D -->|"Not yet"| C
    C -->|"This doesn't<br/>make sense"| B
```

[[CAPTION:Figure]] Six steps, with ways back. Going back early is normal, and cheap.

The arrows that go back matter most. A process that has none isn't a real one. People will go back anyway, but they'll do it quietly.

## One change, step by step

A council tells the park team, "The beds were watered in the rain, and people complained."

1. **Understand.** It would be easy to say, "They want a rain sensor." But the real problem is watering when it isn't needed. The team asks how often it happens, and learns that the forecast was right every time.
1. **Shape.** They decide to use the forecast, and not to add a sensor. They write down how they'll know that it's finished: "If heavy rain is expected within six hours, the box waits."
1. **Build.** They split it up. First, the web service reads the forecast. Next, the box can be told to wait. Last, the council can see why it waited.
1. **Check.** The tester asks what happens if there's no forecast. Nobody had thought of that. They go back, and decide that the box should water as usual.
1. **Release.** Ten boxes get it first, then the rest.
1. **Learn.** After a month, they look. Are there fewer complaints? Did any flowers die?

Step 4 found a gap that belonged to step 2. That is the process working, not failing.

## Who does what

One person can do several of these jobs, and in a small team they will. What matters is that everybody knows who it is.

| Job | They make sure that | Often called |
| --- | --- | --- |
| Choosing | We work on what matters most | Product manager or product owner |
| Shaping | The parts will fit together | Architect or lead engineer |
| Building | It's made well, in small pieces | Developer or engineer |
| Checking | It does what people need, and copes with trouble | Tester, or test and verification |
| Releasing | It reaches people safely | Release manager |

[[CAPTION:Table]] The jobs matter more than the titles.

Bring these people together early. A tester who sees the idea on the first day will ask "What if there's no forecast?" before anyone has built anything.

## Before you start, and before you stop

Agree on two short lists. They save more arguments than any chart.

**Ready to start** means that we know who it's for and how we'll tell that it works. It's also small enough to finish in a few days.

**Done** means that it works, someone else has looked at it, the tests pass, and the instructions are up to date. "Done apart from the testing" isn't done.

There are templates for [ready](../../templates/definition-of-ready.md) and [done](../../templates/definition-of-done.md).

## Work in small pieces

Small pieces are easier to check, easier to undo, and sooner in people's hands. If a piece will take more than a week, look for a way to split it.

Split it so that each part is useful by itself. "The database, then the screen" gives nobody anything until the end. "One council can see why its box waited" gives somebody something now.

Many teams work in rounds of two or three weeks, often called **sprints**. Others take the next job whenever they finish one. Both can work. [Scrum and Kanban](../../primers/scrum-vs-kanban.md) are compared in the primers.

Whichever you use, start less. Six people with twelve half-finished jobs have delivered nothing. With three, finished one after another, they deliver every week.

## When you need more care

A mistake in some products can hurt people. A pump that floods a path is a nuisance, but a pump in a hospital is not. Laws and customers may also ask for proof of what you checked.

You still use the same six steps. You add:

- a link from each need to the test that shows it was met
- checks by someone who didn't build it
- a test of the whole product together, not only the parts
- a record of who agreed to release it, and what they knew

Do this as you go. Making up the records at the end takes longer, and it helps nobody.

## Signs that it's getting in the way

- Work waits longer than it's worked on.
- People fill in forms that nobody reads.
- There's a way round it, and everyone knows it.
- Problems are always found in the last step.

If you see one of these, take a single recent job and draw what really happened to it. Mark the places where it waited. Mend the longest wait first.

## Before you move on

- [ ] Everyone in the team could draw our steps, and they'd look alike.
- [ ] We know what "ready" and "done" mean.
- [ ] The people who test are there at the start.
- [ ] Most jobs take days, not weeks.
- [ ] It's normal to go back a step.
- [ ] After a release, we find out whether it helped.
