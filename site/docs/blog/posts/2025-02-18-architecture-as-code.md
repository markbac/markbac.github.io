---
date: 2025-02-18T09:08:00
authors:
  - markbac
categories:
  - Architecture as Code
slug: architecture-as-code
---

# Architecture as Code: Keeping the Design Beside the Code

Architecture diagrams often live in a slide deck that nobody has opened since the project started. The code moves on and the slides don't. **Architecture as code** means writing the design down as text, and keeping it in the same place as the code. When one changes, the other can change with it.

<!-- more -->

## What it means

Three kinds of thing go into version control next to the software:

| What | Usual form | What it answers |
| --- | --- | --- |
| **The model** | Text that a tool turns into diagrams, such as Structurizr, PlantUML or Mermaid | What are the parts, and how do they fit together? |
| **The decisions** | Short decision records in Markdown | Why is it like this? |
| **The rules** | Automated checks | Is the code still keeping to what we agreed? |

```mermaid
flowchart LR
    A[Change the code] --> B[Change the model and decisions]
    B --> C[One review for both]
    C --> D[Checks run]
    D --> E[Diagrams are redrawn]
```

It's a close relative of _infrastructure as code_, where servers and networks are described in text with tools such as Terraform. That describes what to set up. Architecture as code describes how the whole thing is meant to work.

## Why it's worth doing

- **You can see what changed.** The history shows when a part was added, by whom, and why.
- **The people who write the code see the design.** A change to the design is reviewed like any other change, by the people it affects.
- **One change updates every diagram.** With a modelling tool, you rename a service once and every picture follows.
- **Some rules can check themselves.** A tool such as ArchUnit can fail the build if, for example, the display code calls the database directly.

## What it doesn't do

This is where the idea is often oversold.

- **The model isn't drawn from your code.** Somebody writes it, and somebody has to keep it true. Being in the same place makes that easier. It doesn't make it automatic.
- **Checks don't replace a review.** They catch broken rules. They can't tell you that the rule was wrong, or that the design doesn't suit the problem.
- **It isn't for everybody.** People outside the team may never open the repository, so publish the diagrams somewhere they'll look.

## How to start

1. **Draw one diagram as text.** A [C4](2025-02-18-c4-model.md) context diagram is a good first one: your system, its users, and what it talks to.
2. **Put it in the repository**, beside the code it describes.
3. **Write down the next real decision** as a short record. Don't go back and write up old ones.
4. **Ask about it in reviews.** "Does this change the diagram?" is enough.
5. **Add one automated check**, for the rule that people break most often.
6. **Publish the diagrams automatically**, so there's one place to find the current ones.

Stop there until it's a habit. A small model that's true is worth more than a full one that isn't.

## What can go wrong

- **Too much detail.** If the model lists every class, it will be wrong by Friday. Leave that level to the code.
- **One keeper.** If only the architect can edit it, it's a slide deck with extra steps.
- **Tools before habits.** Changing tool won't help if nobody updates the diagram.

[The Structurizr post](2025-02-18-structurizr.md) shows a model in text. For a comparison of the tools, see [Docs, diagrams and architecture as code](../../guides/deep-dives/docs-diagrams-and-architecture-as-code.md).

*Two older posts on this subject are now combined in this one.*
