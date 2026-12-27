---
title: Architecture and design documentation
---

# Architecture and design documentation

When you buy an old house, you find odd things. There's a step in the hall, and a door that opens the wrong way. You could change them, if only you knew why they were there. Perhaps there's a pipe under that step.

Products are like old houses. This chapter is about leaving a note for the next person: how it's put together, and why.

## The big picture and the details

**Architecture** is the shape of the whole thing: the main parts, what each one does and how they talk to each other. It's hard to change later. **Design** is how you solve one problem inside that shape.

For the park box, "the box can water by itself when it has no signal" is architecture. It affects everything. "It retries after 30 seconds, then a minute" is design. You could change it tomorrow.

Spend your writing time on the first kind. The details change often, and the product itself shows them best.

## Three drawings

Most products can be explained with three drawings, each closer in than the last.

| Drawing | It shows | Who it helps |
| --- | --- | --- |
| **The neighbourhood** | The product as one box, with the people and systems around it | Everyone, including customers |
| **The house** | The main parts, and how they talk | People who work on it |
| **Where it runs** | Which parts are where, and what connects them | People who keep it running |

[[CAPTION:Table]] Three drawings that answer three different questions.

Start with the first one. It's the easiest, and the one that people miss most often. This is the park box:

```mermaid
flowchart LR
    A["Gardener<br/>Checks and<br/>changes times"] --> B["Park watering<br/>service"]
    C["Weather<br/>forecast"] --> B
    B --> D["Council's<br/>repair system"]
    B <--> E["400 boxes<br/>in the parks"]
```

[[CAPTION:Figure]] The neighbourhood: one product, and everything that it touches.

It takes ten minutes to draw. It also raises good questions, such as "What happens when the forecast is missing?"

A drawing should fit on one page, with a name on every line. If you need to explain it for five minutes, draw two simpler ones. The [C4 model](../../primers/c4-model.md) is a well-known way to do this, with more levels if you need them.

## Write down why

Drawings show what you built. They don't show what you decided against, and that is what people argue about a year later.

So keep a short note for each big choice, often called a **decision record**:

> **Use the weather forecast, not a rain sensor**
>
> **Why it came up:** councils complained about watering in the rain.
>
> **We chose:** the forecast, because it was right each time that we checked, and it needs no visits.
>
> **We also looked at:** a sensor on each box. It works without a signal, but leaves block it, and somebody has to clean it.
>
> **What follows:** with no signal, a box may water in the rain. We accept that.

The last part is the most honest and the most useful. Every choice costs something. Say what.

Don't rewrite the note when you change your mind. Write a new one, and link the two. The [decision records guide](../decision-records.md) has more examples.

## Before you build something big

For a large or risky piece of work, write a page or two first, and ask people to pull it apart. Cover the problem, what you plan, what else you considered, what could go wrong, and what you aren't sure about.

The last heading brings the best help. "I'm not sure how this behaves with a flat battery" gets better answers than "Any comments?"

Match the effort to the risk. A small change that's easy to undo needs only a few words. A choice that you'll live with for ten years deserves a week.

There are fuller guides for a [high-level design](../high-level-design.md) and a [software design specification](../software-design-specification.md).

## Keeping it honest

A drawing of what you meant to build is dangerous if it isn't what you built.

- When you change the shape, change the drawing in the same piece of work.
- Put a date on it, so that readers can judge.
- Every few months, ask someone to walk through the drawing and the product side by side.
- If you can't keep a drawing up to date, delete it.

## Before you move on

- [ ] A new person could understand the first drawing in a minute.
- [ ] Every line in our drawings says what passes along it.
- [ ] Our big choices each have a short note that says why.
- [ ] Each note says what the choice costs us.
- [ ] We ask for comments before we build, not after.
- [ ] The drawings match what is really there.
