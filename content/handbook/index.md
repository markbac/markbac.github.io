---
title: Architecture Handbook
author: Mark Bacon
book_title: Architecture Handbook
series: Systems and software architecture
cover: images/front-cover.jpg
rear_cover: images/rear-cover.jpg
---

# Architecture Handbook

**From the smallest chip to the cloud**

![The front cover of the Architecture Handbook](images/front-cover.jpg){ width="35%" } ![The rear cover of the Architecture Handbook](images/rear-cover.jpg){ width="35%" }

This handbook is for people who design connected systems: architects, technical leads, and the engineers who build what gets designed. It follows a product all the way through, from the small computer inside a sensor to the services in the cloud.

A connected product is rarely one system. A smart meter has software on a tiny chip, a radio link to a gateway or the mobile network, and services that collect and study its readings. Each part has its own worries. The chip has kilobytes of memory and a battery that must last for years. The cloud has to cope if demand grows tenfold.

Good architecture keeps both in view at once. This handbook tries to do the same.

## Chapters

| Chapter | What it covers |
| :--- | :--- |
| [1. Introduction to architecture](01-introduction-to-architecture.md) | What architecture is, what an architect does, and the main frameworks: TOGAF, Zachman, 4+1, arc42 and C4 |
| [2. Architecture vision and principles](02-architecture-vision-and-principles.md) | Setting a direction, the skills people need, how decisions are reviewed, and how to measure quality |
| [3. Architecture patterns](03-architecture-patterns.md) | Ways to divide a system, from one well-organised application to many small services, and how smart devices connect |
| [4. API design and management](04-api-design-and-management.md) | How systems talk to each other: kinds of API, data formats, versions and retirement |
| [5. Cloud architecture](05-cloud-architecture.md) | What to rent and what to run yourself, serverless, event streaming, and infrastructure as code |
| [6. IoT and embedded systems](06-iot-and-embedded-systems.md) | Choosing what a device runs, real-time software, low-power protocols and hardware security |
| [7. Security and standards](07-security-and-standards.md) | Security frameworks, the rules for connected products in the UK and EU, and building security in from the start |
| [8. Software development practices](08-software-development-best-practices.md) | Principles for clear code, ways of working, documentation as code, and automated testing |

[[CAPTION:Table]] The chapters of the handbook.

Each chapter follows the same invented product: an alarm that warns a gardener before the greenhouse freezes. You can still read any chapter on its own. If you are new to the subject, read chapters 1 and 2 first. Otherwise, go straight to the one that you need.

```mermaid
flowchart LR
    subgraph F["Start here"]
        C1["1. Introduction"]
        C2["2. Vision and principles"]
    end
    subgraph S["Shape the system"]
        C3["3. Patterns"]
        C4["4. APIs"]
        C5["5. Cloud"]
        C6["6. IoT and embedded"]
    end
    subgraph Q["Build it well"]
        C7["7. Security and standards"]
        C8["8. Development practices"]
    end
    F --> S --> Q
```
[[CAPTION:Figure]] How the chapters fit together.

## Going deeper

These pages go further, and the [glossary](../glossary/index.md) explains the terms:

- **Making and reviewing decisions:** [writing decision records](../guides/decision-records.md), [running an architecture review board](../guides/architecture-review-board.md) and its [checklist](../templates/architecture-review-checklist.md).
- **Designing software:** [architecture principles](../standards/software-architecture-principles.md), [API design and errors](../standards/api-design.md), [software design specifications](../guides/software-design-specification.md) and [the C4 model for connected systems](../guides/c4-model/index.md).
- **Keeping it healthy:** [documentation as code](../guidelines/documentation-as-code.md) and [managing defects](../guides/defect-management-and-debugging.md).
