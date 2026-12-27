---
date: 2025-02-17T09:20:00
authors:
  - markbac
categories:
  - Architecture
slug: architectural-principles
---

# Architectural Principles That People Really Use

Plenty of organisations have a list of architecture principles. Far fewer have one that has ever changed a decision.

<!-- more -->

A principle is a decision that you make once, so that forty people don't have to make it again. It only works if it tells them something.

## The test: does it rule anything out?

Turn the principle round. If nobody would ever choose the opposite, it isn't helping.

| Says nothing | Says something |
| :--- | :--- |
| "We value security" | "Every service proves who is calling, even inside our own network" |
| "Systems should be scalable" | "Any service can be restarted at any time without losing data" |
| "Be cloud-first" | "We rent it unless running it ourselves is what customers pay us for" |
| "Reuse where possible" | "Copy the code twice. Share it the third time" |

You could disagree with everything on the right. That's what makes it useful.

## Write each one the same way

> **It works without the internet.**
>
> **Why:** our customers have poor connections, and they still need the heating.
>
> **What it costs us:** we have to store data on the device and sort out clashes later.
>
> **When we'd break it:** for reports, which can wait.

The third part is the one people leave out. A principle that costs nothing probably isn't one.

## Keep it alive

- **Have few.** Five that people remember are better than twenty that they don't.
- **Write them with the people who'll use them.** A list from above gets a polite nod.
- **Point to them.** Mention the principle in the [decision record](2025-05-15-adr-deep-dive.md) or the review where it settled an argument.
- **Test what you can.** "The app never talks to the database directly" can be checked by a computer on every change.
- **Allow exceptions, in writing.** If the same exception turns up three times, the principle is wrong.
- **Look at them once a year,** and remove one if you can. Give somebody the job of doing so.

There's a [template](../../templates/vision-and-architecture/architecture-principles.md) to copy, and more in the Handbook's chapter on [vision and principles](../../handbook/02-architecture-vision-and-principles.md).
