---
title: Tech Radar
book_title: Tech Radar
author: Mark Bacon
---

# Tech Radar

This is my list of technologies, tools and methods, and what I think of each one. It says what I'd use without a second thought, what I'd try first on something small, and what I'd avoid.

It's one person's view, formed by work on connected devices and the systems behind them. Your list should look different. The last part of this page says how to make one.

On the website there is also a [radar chart](https://markbac.github.io/radar-chart/) that you can search and filter.

| Page | Covers |
| --- | --- |
| [Languages and frameworks](languages-and-frameworks.md) | Programming languages, data formats, and the rules for writing them |
| [Platforms and operations](platforms-and-operations.md) | Operating systems, cloud platforms and the messages between them |
| [Methods and patterns](methods-and-patterns.md) | Ways to design, document, check and deliver |
| [Tools and utilities](tools-and-utilities.md) | Editors, compilers, databases and diagram tools |
| [Directory](directory.md) | Every entry from A to Z |

[[CAPTION:Table]] The radar pages.

## The four rings

Each entry is in one of four rings. The ring is about how sure I am, not about how clever the thing is.

```mermaid
flowchart LR
    Assess["Assess<br/>Read about it"] --> Trial["Trial<br/>Try it on<br/>something small"]
    Trial --> Adopt["Adopt<br/>Use it"]
    Adopt --> Hold["Hold<br/>Don't start<br/>with it"]
```

[[CAPTION:Figure]] Most entries move from left to right. Some never get past the first step, and that's fine.

| Ring | What it means | What to do |
| --- | --- | --- |
| **Adopt** | I know what it's good at and where it hurts | Use it where it fits. You don't need to make a case for it |
| **Trial** | It looks right, but I haven't lived with it | Use it where a mistake is cheap, and know how you'd go back |
| **Assess** | It's interesting, or it suits only some work | Read about it and build something you can throw away |
| **Hold** | There's usually a better choice now | Don't start anything new with it. Move away when you have a reason |

[[CAPTION:Table]] What each ring means.

"Adopt" doesn't mean "always". Microservices are in Adopt because they're well understood, not because every system needs them.

## Make your own

A radar is most useful when a team makes it together. The talking matters more than the picture.

1. **List what you already use.** Include the things nobody chose on purpose.
2. **Put each one in a ring.** Where you disagree, ask what happened the last time you used it.
3. **Write one sentence for each.** Say what it's good for. If nobody can, that tells you something.
4. **Decide what it takes to move.** For example: something moves to Adopt once it has run for real, and more than one person can fix it.
5. **Look at it twice a year.** Take things out as well as putting them in.

Keep the reasons as well as the rings. When a choice is big, write a [decision record](../guides/decision-records.md). If the same argument comes back every month, an [architecture review board](../guides/architecture-review-board.md) or the [advice process](../guides/scaling-architecture/01-advice-process.md) can help to settle it.
