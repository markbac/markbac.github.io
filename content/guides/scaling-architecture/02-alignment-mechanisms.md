---
title: The four alignment mechanisms
---

# The four alignment mechanisms

If everybody can decide, what stops ten teams from going in ten directions? Four simple things, and all of them are about making it easy to see what others are doing.

```mermaid
flowchart LR
    AP(["The advice<br/>process"])
    AP --- A["Decision records<br/>What did we decide?"]
    AP --- B["Advice forum<br/>Who should I talk to?"]
    AP --- C["Principles<br/>What do we care about?"]
    AP --- D["Tech radar<br/>What do we already use?"]
```

[[CAPTION:Figure]] Each one answers a question that teams really ask.

## Decision records

A decision record is a page that says what you decided, what else you considered, and why. Keep it with the code.

Without one, somebody finds an odd choice two years later and decides that the last team didn't know what they were doing. They change it, and find out the hard way what the reason was. With one, they read: "The device has 512 KB of memory. The other database didn't fit."

In the advice process, the record has one more job: it shows whom you asked and what they said. [Writing ADRs and RFCs](../decision-records.md) explains how to write one.

## The advice forum

This is a regular, open hour where people bring decisions that they're working on. It's an easy way to find the people you should ask.

It looks like a review board, but it works differently:

| | Review board | Advice forum |
| --- | --- | --- |
| **Who comes** | A few senior people | Anybody |
| **When you go** | When the design is finished | When you've barely started |
| **What you get** | Yes or no | Ideas, warnings and names |
| **Who decides** | The board | You do |
| **How often** | Once a month | Every week |

[[CAPTION:Table]] A review board and an advice forum.

It has a second benefit: everybody who listens learns how others think. After a few months, people start asking each other the questions before the meeting.

Some organisations need a board as well, for the largest decisions or because of a regulation. [Running an architecture review board](../architecture-review-board.md) shows how to keep one useful. The [architecture review checklist](../../templates/architecture-review-checklist.md) is a good way to prepare for either.

## Principles

A principle helps you to choose when both options look reasonable. "We'd rather buy than build" is a principle. "Write good code" isn't, because nobody would choose the opposite.

- **Write them together.** Rules from above are obeyed when somebody is watching. People keep the ones they helped to write.
- **Keep to about ten.** If you can't remember them, you won't use them.
- **Use them out loud.** "We're going against principle four, and here's why" is a healthy thing to read in a decision record.
- **Change them.** If everybody keeps breaking one, it may be the principle that's wrong.

[Software architecture principles](../../standards/software-architecture-principles.md) has some to start from, and there's a [template](../../templates/architecture-principles.md) for writing your own.

## The tech radar

A tech radar is a list of the technologies that you use, with an opinion about each: adopt, trial, assess or hold. The idea comes from the consultancy Thoughtworks.

It answers two questions quickly. Is there something we already use for this? Has somebody tried this before, and what happened?

It isn't a list of what's allowed. A team can choose something else, but then they know that they're the first, and that they should ask more people.

My own is on the [Tech Radar](../../radar/index.md) page, with some advice on making one.

## Where to start

You don't need all four at once.

1. **Start with decision records.** They cost almost nothing, and they help even if you do nothing else.
2. **Then hold the forum.** Try it for six weeks. If nobody comes, ask why.
3. **Then write the principles.** By now you'll have noticed which arguments keep coming back.
4. **Then make a radar.** Your decision records will tell you what goes on it.
