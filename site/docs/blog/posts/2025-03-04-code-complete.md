---
date: 2025-03-04T09:42:00
authors:
  - markbac
categories:
  - Book reviews
slug: code-complete
---

# Writing Better Software: Lessons from *Code Complete*

Steve McConnell's *Code Complete* is a big book about a plain subject: how to write code that works, and that somebody else can change. The second edition came out in 2004. Some of its examples look old, but the advice doesn't.

<!-- more -->

If I had to boil it down, it would be this: **your head is small, so keep things simple enough to fit in it.** Most of the book follows from that.

## Write for the person who reads it

Code is read far more often than it's written. Compare these:

```python
def chk(d, t):
    return d["t"] < t and not d["s"]
```

```python
def needs_warning(reading, limit):
    too_cold = reading["temperature"] < limit
    return too_cold and not reading["already_sent"]
```

They do the same job. Only one can be checked by a tired person at five o'clock.

## Five habits worth keeping

| Habit | Why it helps |
| :--- | :--- |
| **Give things honest names** | If you can't name it, you may not know what it does |
| **Make each function do one job** | You can understand it, test it and reuse it |
| **Write the steps in plain English first** | Mistakes in the plan show up before there's any code |
| **Check what comes in from outside** | Bad data gets stopped at the door, not found three rooms away |
| **Build in small steps, and test each one** | When it breaks, you know where to look |

## Debug like a scientist

```mermaid
flowchart LR
    A["Make it<br/>happen again"] --> B["Guess<br/>why"] --> C["Test the<br/>guess"]
    C -->|wrong| B
    C -->|right| D["Fix the cause"] --> E["Add a test"]
```

Change one thing at a time. If you change three and it works, you don't know what you fixed.

## Get somebody else to look

Another person will see what you can't, because you read what you meant to write. The book makes a strong case for reviews and pair programming, and says that they find mistakes that testing misses.

## Where I'd be careful

It's a long book, and it's written about code that one team controls. It has little to say about cloud services, open-source libraries or AI assistants. Take the habits, and look elsewhere for the tools.

With an AI writing more of the code, the reading half of the book matters more than ever. Somebody still has to understand it.

## Further reading

- Steve McConnell, *Code Complete* (2nd edition, 2004)
