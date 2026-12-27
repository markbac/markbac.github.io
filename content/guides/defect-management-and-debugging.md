---
title: Defect management and debugging
---

# Defect management and debugging

A defect goes through four steps: somebody reports it, somebody decides how much it matters, somebody finds the cause, and everybody learns from it. When it takes weeks, it's usually because one of those steps was skipped.

This guide explains how to do each step well. The lists and forms are in the templates:

- [Defect report checklist](../templates/defect-report-checklist.md)
- [Debugging checklist](../templates/debugging-checklist.md)
- [Postmortem](../templates/postmortem.md)

```mermaid
flowchart LR
    A["Report<br/>What happened?"] --> B["Sort<br/>How bad?<br/>How soon?"]
    B --> C["Find<br/>What's the<br/>cause?"]
    C --> D["Fix<br/>Will it stay<br/>fixed?"]
    D --> E["Learn<br/>Where else<br/>could it be?"]
```

[[CAPTION:Figure]] The life of a defect.

## Report it so that somebody else can see it

A good report lets a stranger make the problem happen. Compare these two:

| Hard to use | Easy to use |
| --- | --- |
| "The modem is broken again." | "The modem doesn't reconnect after deep sleep when the signal is weak." |
| "Happens sometimes." | "3 times in 100 power cycles." |
| "Latest build." | "Version 2.4.1, board revision C." |
| "I think it's the driver." | "The last line in the log is a timeout. The log is attached." |

[[CAPTION:Table]] The same defect, reported in two ways.

Four things make the difference:

1. **Say where.** Give the hardware, the versions and any settings you changed.
2. **Give the steps.** Try them again yourself before you send them. If it only happens now and then, say how often.
3. **Attach the evidence.** A log beats a description of a log.
4. **Keep to the facts.** Say what you expected and what you got. Leave out blame. If you have a guess, label it as a guess.

Don't wait until the report is perfect. If something is on fire, call somebody first and write it up afterwards.

## Decide how bad it is and how soon to fix it

These are two different questions, and it helps to ask them separately.

- **Severity** is how much harm it does. The person who understands the fault decides.
- **Priority** is how soon to fix it. The person who plans the work decides.

| | Fix it now | It can wait |
| --- | --- | --- |
| **It does a lot of harm** | Devices are losing data today | A crash in a feature that nobody has switched on yet |
| **It does little harm** | The company's name is misspelt on the front page | A log message has a typing mistake |

[[CAPTION:Table]] Severity and priority don't always go together.

Keep to a few levels. The [defect report checklist](../templates/defect-report-checklist.md) has a set to start from. If everything is a top priority, nothing is, so look at the list each week and move things down as well as up.

## Find the cause before you change anything

The slowest way to debug is to change things until the problem goes away. Sometimes it does go away, and you don't know why, so you can't be sure that it won't come back.

Work like this instead:

```mermaid
flowchart LR
    A["Make it happen<br/>every time"] --> B["Guess<br/>what would<br/>explain it"]
    B --> C["Test<br/>the guess"]
    C -->|"wrong"| B
    C -->|"right"| D["Fix it"]
```

[[CAPTION:Figure]] A wrong guess isn't wasted. It tells you where not to look.

**Make it happen on demand.** This is often most of the work. Then make it smaller: take steps away until only the ones that matter are left.

**Say your guess out loud.** "If the buffer is too small, it'll fail with 65 characters and work with 64." A good guess can be proved wrong by one quick test.

**Cut the search in half.** Does it fail in last month's version? Halfway between then and now? `git bisect` does this for you. You can do the same with parts of a system by switching them off.

**Look at what works.** If five devices fail and fifty don't, what's different about the five?

**Suspect your own code first.** It might be the compiler. It almost never is.

### When you're stuck

Everybody gets stuck. It helps to decide in advance what you'll do about it.

- Give yourself a time limit for quick tries. When it runs out, stop and write down what you know.
- Explain the problem to somebody, line by line. Often you'll see it before they do.
- Go for a walk, or go home. Tired people read what they expect to see.
- Say early that it's taking longer than you thought.

### When looking changes the answer

Some faults disappear when you watch them. Timing faults are the usual ones: a debugger or an extra log line slows the program down, and the fault hides.

Record what happened without stopping the program. Toggle a pin and watch it on a logic analyser, or write a few bytes to memory and read them later. If the symptom moves each time you change something unrelated, suspect damaged memory. The cause may be far from where it shows.

## Fix the cause, and only the cause

Before you write the fix, ask whether your explanation covers everything you saw. If it explains most of it, you may have found a different fault.

1. **Write a test that fails.** It proves that you've found the fault, and later that you've fixed it.
2. **Change one thing.** If you change three and it works, you don't know which one did it.
3. **Run all the tests,** not just the new one.
4. **Look for its relatives.** The same mistake is often in more than one place.

Take care with urgent fixes. A rushed fix that breaks something else is worse than an hour of calm. If you can go back to the last good version, do that first, and then think.

## Learn from it

After something serious, sit down together and ask how it was able to happen. Hold the meeting within a few days, while people remember.

**Leave out blame.** Not because nobody made a mistake, but because people who are afraid don't tell you what happened. Ask what made the mistake easy to make and hard to notice.

**Keep asking why.** The first answer is usually technical. The useful one is a few steps further on.

```mermaid
flowchart LR
    A["Gateways went<br/>offline"] --> B["They couldn't<br/>look up addresses"]
    B --> C["The network<br/>changed its servers"]
    C --> D["We'd fixed the old<br/>addresses in the code"]
    D --> E["No test changes<br/>the network settings"]
```

[[CAPTION:Figure]] Each arrow is a "why?". You can act on the last box.

Five is a habit and not a rule. Real failures often have several causes that met on the same day. If you find two, follow both.

**Finish with a short list of actions.** Give each one a name and a date. Three that happen are better than ten that don't. The [postmortem template](../templates/postmortem.md) has a form for all of this.

## Where to go next

- [Root cause analysis](../primers/root-cause-analysis.md), for more ways to find causes
- [Reviewing code](code-review.md), to catch defects before they're in
- [Hardware-in-the-loop and automated testing](hil-and-automated-testing/index.md), to test the things that only go wrong on real devices
- [Logging, debug and diagnostics](../guidelines/logging-debug-and-diagnostics.md), so that the evidence is there when you need it
- [C coding standard](../standards/c-coding-standard.md), [software architecture principles](../standards/software-architecture-principles.md) and [API design and error handling](../standards/api-design.md)
- [Design review checklist](../templates/design-review-checklist.md), [code review checklist](../templates/code-review-checklist.md) and [architecture review checklist](../templates/architecture-review-checklist.md)

Much of the debugging advice here follows Steve McConnell's *Code Complete*, which has a good chapter on it.
