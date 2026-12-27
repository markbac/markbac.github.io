---
title: Scaling the practice of architecture
---

# Scaling the practice of architecture

One architect can help one or two teams. With ten teams, that stops working. There isn't enough of that person to go round, and hiring more of them only moves the problem.

This guide describes another way: let the teams make the decisions, and make sure that they talk to the right people first.

## Why the usual way stops working

When every design has to be approved by a few people, one of two things happens:

- **Everybody waits.** The teams are ready, but the architects are busy.
- **Nobody asks.** The teams get tired of waiting and go ahead. You find out later that you have four ways to store the same thing.

Often you get both.

```mermaid
flowchart LR
    subgraph before["Approval: everybody waits for one group"]
        T1["Team"] --> A["Architects"]
        T2["Team"] --> A
        T3["Team"] --> A
    end
    subgraph after["Advice: each team decides, after asking"]
        D["Team decides"] --> P1["Asks the people<br/>it will affect"]
        D --> P2["Asks the people<br/>who know"]
    end
```

[[CAPTION:Figure]] The difference is who decides.

## What it rests on

1. **Anybody can do architecture.** It's a kind of thinking, not a job title.
2. **The people who live with a decision should make it.** They'll be the ones who get called at night.
3. **Asking comes before deciding.** You're free to choose, but you aren't free to surprise people.
4. **Decisions are written down where everybody can see them.** Otherwise the next team starts from nothing.

## What's in this guide

| Chapter | What you'll learn |
| --- | --- |
| [The advice process](01-advice-process.md) | One rule for making decisions without waiting for approval |
| [The four alignment mechanisms](02-alignment-mechanisms.md) | How to stop ten teams from going in ten directions |

[[CAPTION:Table]] The two chapters.

## What architects do instead

They don't disappear. They stop being the people who say yes or no. They become the people whom everybody wants to ask. They spend their time teaching, joining things up, and noticing when two teams are about to solve the same problem.

That's a harder job than approving designs, and a more useful one. It can also feel like losing something, so talk about it openly.

## When not to do this

- **You have one or two teams.** Just talk to each other.
- **The law names a person who must approve.** Safety and data protection often work this way. Keep that approval, and use the advice process for everything else.
- **Mistakes are punished.** Nobody will take a decision that could be held against them. Work on that first.

## Related pages

- [Writing ADRs and RFCs](../decision-records.md)
- [Running an architecture review board](../architecture-review-board.md)
- [Architecture review checklist](../../templates/architecture-review-checklist.md)
- [Software architecture principles](../../standards/software-architecture-principles.md)
- [Architecture Handbook](../../handbook/index.md)
- [Tech Radar](../../radar/index.md)

The ideas come from Andrew Harmel-Law, who described them in [Scaling the practice of architecture, conversationally](https://martinfowler.com/articles/scaling-architecture-conversationally.html) and later in the book *Facilitating Software Architecture*.
