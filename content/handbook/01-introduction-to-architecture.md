---
title: Introduction to architecture
---

# Introduction to architecture

You can repaint a kitchen in a weekend. Moving the kitchen to the other side of the house is a different matter, because the pipes, the drains and the walls all have opinions about it.

Systems are the same. Some decisions are paint, and you can change them on Friday. Others are drains. **Architecture is the set of decisions that are hard to change later**, so it is worth getting them roughly right early.

This handbook uses one invented product in every chapter: **a greenhouse alarm**. A small battery sensor measures the temperature. A gateway in the house passes the readings on. A cloud service stores them, and sends the gardener a message before the tomatoes freeze.

## What counts as architecture?

The international standard for describing architecture, ISO/IEC/IEEE 42010, talks about a system's basic concepts, its parts, how they relate, and the principles that guide its design. In everyday terms, a decision is architectural when most of these are true:

- **It is costly to undo.** Choosing the radio in the greenhouse sensor fixes the battery, the range and the price.
- **It affects more than one part.** The format of a reading matters to the sensor, the gateway and the cloud.
- **It is about how the system behaves, and not only what it does.** "Send a warning" is a feature. "Send it within a minute, even when the broadband is down" is architecture.

The name of a variable is not architecture. Neither is the colour of a button, however long the meeting about it.

## Four levels

People use the word "architect" for quite different jobs. It helps to ask which level they mean.

| Level | The question it answers | In our example | Who cares most |
| :--- | :--- | :--- | :--- |
| **Enterprise** | How does technology serve the whole organisation? | Should all our garden products share one customer account? | Directors and heads of department |
| **Solution** | How do the parts of one product work together? | Sensor, gateway, cloud and phone app | Product managers and lead engineers |
| **Software** | How is one program built inside? | The modules of the cloud service | The team that writes it |
| **Embedded** | How do the hardware and its software share the work? | Which chip, how much memory, how long the battery lasts | Firmware and hardware engineers |

[[CAPTION:Table]] Four levels of architecture.

The levels are connected. A choice at one level limits the next.

```mermaid
flowchart TD
    E["Enterprise<br>All our products"] --> S["Solution<br>One product"]
    S --> A["Software<br>Inside the cloud service"]
    S --> D["Embedded<br>Inside the sensor"]
    D <-->|"Readings and settings"| A
```
[[CAPTION:Figure]] Each level sets the limits for the one below.

## What an architect does

There is an old picture of the architect: someone who writes a very long document, hands it over, and is never seen again. It doesn't work. The people who build the system find the problems, and the person who could change the design isn't there.

A good architect does four things:

1. **Sets a direction** that is clear enough for teams to make their own decisions. [Chapter 2](02-architecture-vision-and-principles.md) covers this.
2. **Makes trade-offs visible.** Reporting every minute flattens the battery. Reporting every hour might miss the frost. Somebody has to say so, choose, and [write down why](../guides/decision-records.md).
3. **Arranges reviews** that help and do not only judge. See [running an architecture review board](../guides/architecture-review-board.md).
4. **Stays close to the work.** Read the code, watch a release, hold the device. Without that, an architect's advice slowly goes out of date.

You may not have the job title. If you make these decisions, you are doing the job.

## Frameworks you will hear about

A framework is a ready-made list of things to think about. None of them designs the system for you. Pick the lightest one that helps.

| Framework | What it is | Use it when |
| :--- | :--- | :--- |
| **TOGAF** | A step-by-step method for changing a whole organisation's technology | The change is large, and will take years |
| **Zachman** | A grid of questions to check that nothing is missing | You want a checklist, not a method |
| **4+1** | Five views of one system | Different people need different pictures |
| **arc42** | A template with twelve sections | You need to document a system |
| **C4** | Four levels of diagram, from the whole picture to the detail | You need to draw a system |

[[CAPTION:Table]] Five frameworks, and when each one helps.

For most products, **arc42 for the words and C4 for the pictures** is enough.

### TOGAF

TOGAF comes from The Open Group. Its centre is the Architecture Development Method: agree the vision, describe the business, describe the systems and the technology, plan the move, then manage the change and go round again.

```mermaid
flowchart LR
    V["Vision"] --> B["Business, systems<br>and technology"]
    B --> P["Plan the move"]
    P --> M["Oversee the work"]
    M --> C["Manage change"]
    C --> V
```
[[CAPTION:Figure]] The TOGAF method, with its eight phases grouped into five steps.

It suits a bank that is replacing thirty systems. For a greenhouse alarm, it would take longer than the product.

### Zachman

John Zachman's grid asks six questions, **what, how, where, who, when and why**, from six points of view, from the person planning to the person using the result. That makes 36 boxes. Few people fill them all in, but the six questions are a quick test of any design. "When" is the one that is most often forgotten.

### The 4+1 views

Philippe Kruchten noticed that one diagram cannot serve everybody. He suggested four views, held together by a fifth.

```mermaid
flowchart TD
    U["Scenarios (+1)<br>'It is 2 a.m. and freezing'"]
    U --> L["Logical<br>What are the main ideas?"]
    U --> D["Development<br>How is the code arranged?"]
    U --> P["Process<br>What happens at the same time?"]
    U --> F["Physical<br>What runs where?"]
```
[[CAPTION:Figure]] Scenarios check that the four views agree with each other.

### arc42

arc42 is a free template. Its twelve sections are:

1. Introduction and goals
2. Constraints
3. Context and scope
4. Solution strategy
5. Building blocks
6. How it runs
7. Where it is deployed
8. Ideas used throughout, such as security and error handling
9. Decisions
10. Quality requirements
11. Risks and technical debt
12. Glossary

Leave a section out if you have nothing useful to say. An empty heading helps nobody. The template works well as plain text files beside the code. See [documentation as code](../guidelines/documentation-as-code.md).

### C4

Simon Brown's C4 model draws a system at four levels: its **context**, the **containers** (programs and data stores) inside it, the **components** in each, and the **code**. Most teams need only the first two. The [C4 guide](../guides/c4-model/index.md) has examples.

## In short

- Architecture is the decisions that are hard to undo.
- Ask which level somebody means before you argue about the answer.
- Use a framework as a checklist, and only as much of it as you need.

[Chapter 2](02-architecture-vision-and-principles.md) is about setting a direction and keeping to it.
