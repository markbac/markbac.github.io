---
date: 2025-02-18T09:06:00
authors:
  - markbac
categories:
  - Architecture
slug: architecture-vision
---

# What Is an Architecture Vision, and Why Does It Matter?

An architecture vision is a short description of where your systems are heading, and why. It isn't a design. It's what lets six people make separate decisions that still fit together.

<!-- more -->

## What goes in it

Four things, on a few pages:

```mermaid
flowchart LR
    A["Where we<br/>are now"] --> B["Now,<br/>next, later"] --> C["Where we<br/>want to be"]
    D["The rules we'll<br/>stick to"] -.-> B
```

Here's one for an imaginary booking service:

> **Now:** one large program does everything. Every change means testing all of it, so we release four times a year.
>
> **In two years:** we can change prices, bookings and payments separately, and release any of them on any day.
>
> **How:** first, put automatic tests around payments. Next, move payments out. Later, do the same for prices.
>
> **Rules:** a customer never loses a booking. We only split something when it's slowing us down.

That's fewer than a hundred words, and a new starter could use it on their first day.

## Who it's for

| Reader | What they want from it |
| :--- | :--- |
| **Whoever pays** | What do I get, and roughly when? |
| **Product people** | What will become easier, and what has to wait? |
| **Engineers** | If I have to choose, which way should I lean? |

If only architects can understand it, write it again.

## What goes wrong

- **It's all destination.** A beautiful picture of the future with no first step gets admired and ignored.
- **It hides the awkward parts.** If "now" doesn't mention the thing that everybody complains about, nobody will believe the rest.
- **It's never looked at again.** Read it once a year. Change it when the business changes, and stop using it when you've arrived.
- **It names products and not aims.** "Move to Kubernetes" isn't a vision. What would that let you do?

## Start small

Get three or four people in a room for an hour, and answer the four questions on a whiteboard. Type it up the same day and show it to somebody who wasn't there. Their questions will show you what's missing.

There's a [template](../../templates/vision-and-architecture/architecture-vision.md), and a fuller example in the [Architecture Handbook](../../handbook/02-architecture-vision-and-principles.md).
