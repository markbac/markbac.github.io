---
date: 2025-05-15T09:17:00
authors:
  - markbac
categories:
  - Docs as Code
slug: rfc-deep-dive
---

# Deep Dive into RFCs: Agreeing a Design Before You Build It

Design discussions tend to happen in chat, in email and in the corridor. A month later, nobody can remember what was agreed or why. An **RFC**, short for Request for Comments, gives the discussion one home. You write down what you'd like to do, and ask people to pick holes in it before anything is built.

<!-- more -->

This post covers when to write one, what goes in it, and how to get from a draft to a decision.

---

## RFC or ADR?

They're easy to mix up. An RFC is the **conversation**. An Architecture Decision Record (ADR) is the **answer**.

| | RFC | ADR |
| --- | --- | --- |
| **When** | Before the decision | Once it's made |
| **Says** | "Here's an idea. What have I missed?" | "We chose this, and here's why" |
| **Changes** | Often, as comments come in | Rarely; a new ADR replaces an old one |

Link them both ways. The ADR stays short, and anybody who wants the whole argument can follow the link.

---

## When to write one

| Situation | Example |
|--------|---------|
| A new direction | Split one large application into services |
| Work that crosses teams | A shared configuration service |
| A real disagreement | Kafka or Redis Streams? |
| Choosing a product you'll be tied to | Which sign-in service to use |
| A change that's hard to undo | Moving every customer to a new data format |

If one team can decide it, and undo it next week, just do it. You don't need an RFC to rename a function.

---

## What goes in it

```markdown
---
title: "RFC-005: Use gRPC between our own services"
status: "draft"
author: "team-api"
created: "2025-05-01"
comments-close: "2025-05-15"
---

## Summary
Two or three sentences. What do you want to do?

## Why
What problem does this solve? What happens if we do nothing?

## Proposal
How it would work, with a diagram if it helps.

## Alternatives
What else did you consider, and why not those?

## Costs and risks
What gets worse? Who is affected?

## Getting there
The steps, and how to go back if it doesn't work.

## Open questions
What aren't you sure about?

## Decision
Added at the end: what was decided, by whom, and why.
```

**Alternatives** and **Open questions** are the two sections people skip, and the two that get the most useful comments.

There's a ready-made version to copy on the [RFC template page](../../templates/vision-and-architecture/rfc.md).

---

## A short example

> **Summary.** Use gRPC for calls between our own services. Leave the public interface as it is.
>
> **Why.** Our services send each other large amounts of data as text, thousands of times a second. Measurements show that turning it into text and back takes a fifth of the response time.
>
> **Alternatives.** *Keep what we have, and send less data:* cheaper, and worth doing anyway, but it only solves part of the problem. *Use a message queue:* good for work that can wait, and these calls can't.
>
> **Costs and risks.** Web browsers can't call gRPC directly. Our monitoring needs changing. Two teams have never used it.
>
> **Getting there.** Start with the busiest pair of services. Measure for a month. Then decide whether to go on.
>
> **Open questions.** Does our load balancer support it?

Notice that it gives a measurement, says what gets worse, and starts small.

---

## From draft to decision

```mermaid
flowchart LR
    A[Draft] --> B[Discussion]
    B --> C[Revise]
    C --> B
    B --> D{Decision}
    D -->|Yes| E[Accepted: write the ADR]
    D -->|No| F[Rejected: say why]
    D -->|Not yet| G[Deferred: say what's missing]
```

1. **Draft.** Show it to one or two people first.
2. **Discussion.** Open it to everyone affected, with a closing date.
3. **Decision.** A named person decides, and writes down the reason.
4. **Follow-up.** Link the work to the RFC. If the plan changes, add a note. Don't rewrite history.

Keep the rejected ones. "We looked at that in March, and here's why we didn't" saves a lot of time.

---

## Running the review

- **Comment in one place.** A pull request works well, because each comment sits beside the line it's about.
- **Ask people by name.** "Any thoughts, everyone?" gets silence.
- **Set a closing date.** One or two weeks is plenty for most.
- **Say who decides.** Comments aren't votes.
- **Write down the objections**, even when you go ahead anyway. It shows that you listened, and they may turn out to be right.

---

## When it goes wrong

| Problem | Try this |
|--------|-----|
| Nobody reads them | Make them shorter. Two pages is a good limit |
| It goes on for ever | Set a closing date, and keep to it |
| It's already been built | Write the RFC sooner, or call it documentation |
| Only the loudest people comment | Ask the quiet ones directly |
| Everything needs one | Agree what doesn't |

---

## Final thoughts

An RFC slows you down a little, at the point where slowing down is cheap. It also gives a new joiner, or a quiet colleague, the same chance to spot the flaw as the most senior person in the room.

Start with one. Pick the next decision that people keep coming back to, write two pages, and set a date.

*This post now includes an older one, "Using RFCs to improve software design".*

---

📘 Next in the series: [Writing a Software Design Specification](2025-05-15-sds-docs-as-code.md)
