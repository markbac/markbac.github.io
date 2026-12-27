---
title: Reviewing code
---

# Reviewing code

A code review is one person reading another person's change before it goes in. Done well, it finds mistakes, spreads knowledge and makes the next change easier. Done badly, it's slow, and people dread it.

This guide is about how to read a change and how to talk about it. For the list of things to check, use the [code review checklist](../templates/code-review-checklist.md).

## What a review is for

You're not there to catch somebody out. You're asking three questions:

1. **Is it right?** Does it do what was wanted, including when things go wrong?
2. **Can we live with it?** Could somebody else understand it, and change it safely, in two years?
3. **What could it break?** Which parts are risky, and has anybody tested them?

Finding faults isn't the only benefit. When Alberto Bacchelli and Christian Bird studied reviews at Microsoft, they found that people expected to find defects. What they also got was shared knowledge, more awareness of each other's work, and better solutions.

## Who does what

| Role | What they look after |
| :--- | :--- |
| **Author** | A small change, a clear description, and tests. Answers each comment, or says why not |
| **Reviewer** | Reads it properly, looks for risk, and replies soon |
| **Maintainer** | Decides when it goes in, and keeps the team's standards |

[[CAPTION:Table]] The three roles in a review. On a small team, the reviewer is often the maintainer too.

## Before you ask for a review

If you're the author, most of the work of a good review happens before anybody else sees it.

- **Keep it small.** Split a large change into steps that each make sense alone.
- **Say why.** What's the problem, what did you choose, and what did you decide against? Use the [pull request template](../templates/pull-request-and-commits.md).
- **Point to the hard part.** "I'm least sure about what happens when the connection drops" saves the reviewer an hour.
- **Read it yourself first.** You'll find the leftover debug line before anybody else does.
- **Let the tools go first.** Formatting and simple mistakes are a job for the computer.

## Read it from the outside in

Most people start at the first changed line and work down. It's the hardest way, because you see the pieces before you know what they're for.

```mermaid
flowchart LR
    A["Why?<br>Read the<br>description"] --> B["Shape<br>Is this the<br>right design?"]
    B --> C["Edges<br>What goes in,<br>what comes out?"]
    C --> D["Inside<br>The difficult<br>parts"]
    D --> E["Checklist<br>What did<br>I miss?"]
```
[[CAPTION:Figure]] Start with the reason for the change, and finish with the checklist.

1. **Why.** What problem does it solve? If the description doesn't tell you, stop and ask. A review isn't a guessing game.
2. **Shape.** Is it in the right place? Is there a simpler way? If the design is wrong, say so now. There's no point in discussing names in code that's going to change.
3. **Edges.** Look at each function from the outside. What does it promise? What happens if it fails?
4. **Inside.** Read the difficult logic, the error handling, and anything that runs at the same time as something else.
5. **Checklist.** Use it last, as a safety net. It catches what you forgot, but it can't do the thinking.

The list of changed lines hides what's around them. If a change isn't tiny, open the whole file.

## Spend your time where the risk is

You can't give every line the same attention, and you shouldn't try.

| Look hard at | Look quickly at |
| :--- | :--- |
| What happens when something fails | Formatting |
| Security, passwords and keys | Renamed variables |
| Anything shared between threads or interrupts | Small private helpers |
| Timing, memory and hardware registers | Generated files |
| Software updates, and anything that's hard to undo | Text changes |
| Old code that has no tests | Code that's well tested already |

[[CAPTION:Table]] Where mistakes cost the most, and where they cost the least.

A good way to find problems is to try to break it in your head. What if the number is zero? What if the message arrives twice, or late, or not at all? What if the battery dies halfway through? If there's no test for it, ask for one.

## Know when to stop

Reading code closely is tiring, and tired people miss things. SmartBear studied reviews at Cisco, and suggests these limits:

- no more than 200 to 400 lines at a time
- no faster than 500 lines an hour
- no more than about 60 minutes without a break.

If a change is too big for that, the answer isn't to try harder. Ask the author to split it.

Stop, too, if the design is wrong. Talk about that first, and come back to the lines later.

## Say it so that people can use it

The same point can start an argument or start a conversation.

| Instead of | Try |
| :--- | :--- |
| "This is wrong." | "If the pointer is null here, I think we'd crash. Could we check it first?" |
| "Why didn't you use a state machine?" | "Would a state machine make this easier to follow? The one in the pump code is similar." |
| "This makes no sense." | "I got lost at the second loop. What does it do?" |
| "You don't handle bad data." | "Could we add a test for when the sensor returns rubbish?" |
| "Fix your formatting." | Nothing. Let the tool do it. |

[[CAPTION:Table]] The same comments, said two ways.

A useful comment says what you saw, why it matters, and what might help. Four habits make it work:

- **Assume that there was a reason.** Often there was, and you'll learn it.
- **Say how much it matters.** Start with "Must fix", "Suggestion" or "Question". Otherwise the author has to guess.
- **Put the big things first.** One comment about the design will be lost among twenty about spaces.
- **Say what's good.** People repeat what gets noticed.

If you've gone back and forth three times, talk to each other. Then write down what you decided, so that it isn't lost.

## Let go of your own taste

You'll often see code that you'd have written differently. If it's right, clear and safe, let it in. "I'd have done it the other way, but this is fine" is a perfectly good comment.

Clever code is different. If it saves four lines and takes ten minutes to understand, ask for the plain version. Somebody will have to fix it one night, in a hurry, without the author there. Speak up for that person.

## When to say yes

Ask yourself:

- Do I understand what it does, and why it's done this way?
- Would I be happy to look after it?
- Do I know what happens when it fails?

Three yeses mean that you should approve it. It doesn't have to be perfect, only better than what was there. If one of them is a no, help the author to get it there.

## Agree on this as a team

It's much easier to review well if everybody expects the same things. Copy these, and change what doesn't suit you.

1. We review the code, not the person.
2. We reply within a day, even if it's only to say when we'll look.
3. We keep changes small.
4. We say why, and we say how much it matters.
5. If the design is wrong, we stop and talk.
6. We don't argue about style. We agree on a tool, and let it decide.
7. Everybody reviews, and everybody gets reviewed.

## If you're reviewing embedded code

The same approach works, with some extra places to look:

- values shared with an interrupt
- counters that overflow and start again at zero
- state machines that can get stuck
- how much memory and time it uses in the worst case
- what the watchdog does if this code hangs
- whether an update that fails halfway leaves a working device.

The [checklist](../templates/code-review-checklist.md) has sections for timing, memory and hardware.

## Further reading

### Studies of code review

- Jason Cohen, *Best Kept Secrets of Peer Code Review* (SmartBear, 2006), and SmartBear's [summary of best practices](https://smartbear.com/learn/code-review/best-practices-for-peer-code-review/). The limits above come from here.
- Alberto Bacchelli and Christian Bird, [Expectations, outcomes, and challenges of modern code review](https://www.microsoft.com/en-us/research/publication/expectations-outcomes-and-challenges-of-modern-code-review/) (2013). The Microsoft study.
- Caitlin Sadowski and others, [Modern code review: a case study at Google](https://research.google/pubs/modern-code-review-a-case-study-at-google/) (2018).
- Michael Fagan's original work on inspections at IBM.
- The Software Engineering Institute's material on inspections and finding defects early.

### Books

- Steve McConnell, *Code Complete*. How to think about code.
- Robert C. Martin, *Clean Code*. Strong opinions, and useful on readability.
- Robert C. Martin, *Clean Architecture*. On where to draw the lines between modules.
- Steve McConnell, *Rapid Development*. On projects and risk.
- Tom DeMarco and Timothy Lister, *Peopleware*. On people and teams.
- Titus Winters, Tom Manshreck and Hyrum Wright, *Software Engineering at Google*. On how reviews work at a large company.
- Robert C. Seacord, *Effective C*. Better habits in C.
- Michael Barr, *Embedded C Coding Standard*. Rules that prevent common faults.

### Standards and guidelines

- MISRA C, which gives a reason for each rule. See [our page on MISRA C](../standards/misra-c.md).
- ISO 26262-6, on software for road vehicles.
- IEC 61508-3, on software for safety in industry.
- EN 50128, on software for railways.
- The SEI CERT C Coding Standard, on secure code.
- NASA's software coding guidelines.
- Barr Group's webinars on state machines and safety.
