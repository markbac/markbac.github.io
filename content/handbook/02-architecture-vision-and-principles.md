---
title: Architecture vision and principles
---

# Architecture vision and principles

Three teams are building parts of the greenhouse alarm. The sensor team sends temperatures in tenths of a degree, to save space. The cloud team expects whole degrees. The app team shows Fahrenheit, because nobody said otherwise. Each choice is sensible, and the gardener is told that it is 215 degrees.

Nobody made a mistake. They had no shared direction. This chapter is about giving people one, checking that it is followed, and saying what "good" means in numbers.

## A vision that people can use

An architecture vision says where the system is going, and why. It has four parts, and fits on a few pages.

| Part | The question | For the greenhouse alarm |
| :--- | :--- | :--- |
| **Where we are** | What is true today, including the awkward parts? | One program does everything, and only one person understands it |
| **Where we want to be** | What should be true in a few years? | We can add a new kind of sensor in a month |
| **How we will get there** | What comes now, next and later? | Agree the format of a reading. Then split out the alerts. Then add soil sensors |
| **Principles** | How do we choose when two good things conflict? | "A warning must work without the internet" |

[[CAPTION:Table]] The four parts of an architecture vision.

The plan is whatever closes the gap between the first two.

```mermaid
flowchart LR
    N["Where we are"] --> G["The gap"]
    W["What the business needs"] --> T["Where we want to be"]
    T --> G
    G --> R["Now, next, later"]
    R --> S["Small steps,<br>each one useful"]
```
[[CAPTION:Figure]] From today to the aim, in small steps.

**A principle must rule something out.** "We value quality" doesn't, because nobody would choose the opposite. "A warning must work without the internet" does. It costs money, and it settles arguments. Five that people remember are better than twenty that they don't. The templates for [a vision](../templates/architecture-vision.md) and [principles](../templates/architecture-principles.md) are a place to start.

## The skills you need

A vision needs people who can carry it out. The **Skills Framework for the Information Age** (SFIA) gives you a common way to describe skills, so that "senior" means the same thing in two teams. It has seven levels of responsibility.

| Level | SFIA's name | In plain words |
| :--- | :--- | :--- |
| 1 | Follow | Does set tasks, with close help |
| 2 | Assist | Does routine work, with some help |
| 3 | Apply | Plans and does their own work |
| 4 | Enable | Does complex work and guides others |
| 5 | Ensure, advise | Answers for an area of work |
| 6 | Initiate, influence | Shapes how a large part of the organisation works |
| 7 | Set strategy, inspire, mobilise | Sets direction at the top |

[[CAPTION:Table]] The seven SFIA levels of responsibility.

SFIA also describes individual skills, each with a short code. Those closest to this handbook are solution architecture (ARCH), enterprise and business architecture (STPL), systems design (DESN), programming (PROG) and emerging technology monitoring (ETMG).

Use it to find gaps, and not to rank people. If nobody in the team has done embedded security before, that is useful to know in the first month.

## Reviews that help

A review has one purpose: to find a costly mistake while it is still cheap. Three layers work together.

```mermaid
flowchart LR
    D["Write down<br>the decision"] --> P["Ask other people<br>before you build"]
    P --> T["Let tests<br>watch it afterwards"]
    T -.->|"It has drifted"| D
```
[[CAPTION:Figure]] Write it, discuss it, then let a machine keep watch.

**Decision records.** For each important decision, write one page: the problem, the choices, what you chose, and what it will cost you. Keep it with the code. In two years, somebody will ask "why on earth did they do that?" The page answers them. See [writing decision records](../guides/decision-records.md).

**A review board.** A small group looks at the larger designs. Keep it regular and short, and let people bring half-finished ideas. If a board only says yes or no at the end, people will learn to visit it last. See [running a review board](../guides/architecture-review-board.md) and its [checklist](../templates/architecture-review-checklist.md).

**Automatic checks.** Some rules can be tested on every change. These tests are often called fitness functions. For example:

- The code that decides whether to send a warning never talks to the database directly.
- The sensor's program still fits in its memory, with room to spare.
- Every web service still matches its published description.

## Saying what "good" means

"It must be fast and reliable" sounds clear until two people try to test it. ISO/IEC 25010 lists the qualities that a product can have. The 2023 edition has nine. Use the list to ask what matters, then put a number on the few that do.

| Quality | What it means | A target for the greenhouse alarm |
| :--- | :--- | :--- |
| **Functional suitability** | It does the right thing | A warning at 2 °C, every time |
| **Performance efficiency** | It is quick, and does not waste resources | The warning arrives within one minute |
| **Compatibility** | It works beside other things | It shares a home's Wi-Fi without trouble |
| **Interaction capability** | People can use it | Set up in ten minutes, without help |
| **Reliability** | It keeps working | It still warns when the broadband is down |
| **Security** | It resists misuse | Nobody else can read or change the settings |
| **Maintainability** | It can be changed | A new kind of sensor in a month |
| **Flexibility** | It suits new places and sizes | It works with ten sensors or a thousand |
| **Safety** | It does no harm | A fault never leaves a heater switched on |

[[CAPTION:Table]] The nine qualities in ISO/IEC 25010:2023. The targets are invented.

You cannot have the best of all nine. More security can mean a slower set-up. A quicker warning can mean a shorter battery life. So choose three or four that matter most, and say so.

### Write a scenario, not a wish

A good requirement tells a very short story: something happens, the system responds, and you can measure the result.

- **A wish:** "The system must be secure."
- **A scenario:** "When a device without a valid certificate tries to connect, the service refuses it within one second and records the attempt."

There is a [template for scenarios](../templates/nfr-scenario.md).

### Compare designs against the scenarios

The Architecture Tradeoff Analysis Method (ATAM), from the Software Engineering Institute, turns this into a workshop. The people involved agree the most important scenarios, walk each design through them, and note the risks and trade-offs. The full version takes days. A [lighter version](../primers/lightweight-architecture-evaluations.md) on a whiteboard finds many of the same problems in an afternoon.

## In short

- A vision says where you are, where you want to be, and how you will get there.
- A principle that rules nothing out is a slogan.
- Give each important quality a number that somebody can test.

[Chapter 3](03-architecture-patterns.md) looks at the shapes that a system can take.
