---
date: 2025-02-18T09:10:00
authors:
  - markbac
categories:
  - Architecture
slug: pragmatic-architecture-process
---

# A Pragmatic Architecture Process

Too much process and nothing gets built. Too little, and the same argument happens every month. This is a version in between. It suits a phone app, a cloud service or a box of electronics, and it doesn't mind whether you call your project agile.

<!-- more -->

## Six steps

```mermaid
flowchart LR
    A["1. Understand"] --> B["2. Explore"] --> C["3. Decide"] --> D["4. Build"] --> E["5. Check"] --> F["6. Learn"]
    F -.-> B
```

| Step | The question | What you should have at the end |
| :--- | :--- | :--- |
| **1. Understand** | Who is it for, and what must it connect to? | One [context drawing](../../guides/architecture-and-design/c4-model/03-system-context.md), and the three or four qualities that matter most |
| **2. Explore** | What are the choices, and what worries us? | Two or three options, and a rough test of the riskiest part |
| **3. Decide** | Which one, and why? | A short design and a few [decision records](2025-05-15-adr-deep-dive.md) |
| **4. Build** | Is it still what we meant? | Working parts, with automatic checks on the rules that matter |
| **5. Check** | Does it do what we promised? | Tests of the qualities from step 1 |
| **6. Learn** | What would we do differently? | One or two changes that somebody will really make |

You'll go round many times. The first trip might take a week.

## Do the worrying part first

Most projects start with what they know how to do. It feels like progress, and it leaves the nasty surprise until the end.

So ask: what could make the whole idea fail? Then try that first, as roughly as you like. If the battery has to last five years, measure the radio before you design the case.

## Do less when you can

| If the choice is... | Then... |
| :--- | :--- |
| Easy to undo | Decide today, and move on |
| Hard to undo, but known ground | One page, and one other person to read it |
| Hard to undo, and new to you | Try it out first, then get a [proper review](../../guides/architecture-and-design/architecture-review-board.md) |

## Hardware changes the timing

You can fix a website this afternoon. You can't fix ten thousand circuit boards. When there's hardware, "hard to undo" arrives early, on the day that the board goes to be made. Settle anything that depends on it before then: memory, connectors, power, and how the software will be updated.

## Think about its whole life

Ask these early, because the answers change the design:

- **Making it:** how will each one be tested and given its identity?
- **Looking after it:** who fixes it in year five, and how do they reach it?
- **Ending it:** how do you switch it off, and what happens to the data?

## If you only do three things

1. Draw what it connects to.
2. Test the scariest part first.
3. Write down each big decision, and why.

The [Architecture Handbook](../../handbook/index.md) follows one product through the whole of this.
