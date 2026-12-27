---
date: 2025-02-17T09:28:00
authors:
  - markbac
categories:
  - Architecture
slug: architectural-governance
---

# Architectural Governance: How ADRs, RFCs, Review Boards and a Vision Fit Together

"Governance" sounds like a committee that says no. Done well, it's a few light habits that help people to make good decisions, and to remember why they made them.

<!-- more -->

## Four parts, four questions

| Part | The question it answers | When |
| :--- | :--- | :--- |
| **Architecture vision** | Where are we going? | At the start, and looked at again each year |
| **Request for comments** (RFC) | Is this a good idea? | Before a big decision |
| **Review board** | Has anybody seen this go wrong before? | While it can still be changed |
| **Decision record** (ADR) | What did we decide, and why? | As soon as it's decided |

They work in a loop:

```mermaid
flowchart LR
    V["Vision"] --> R["RFC:<br/>suggest it"]
    R --> B["Review:<br/>improve it"]
    B --> A["ADR:<br/>record it"]
    A --> C["Build it"]
    C --> L["Learn"]
    L -.-> V
    L -.->|"we'd choose<br/>differently now"| R
```

**Don't rewrite an old decision record.** When you change your mind, write a new one that replaces it, and mark the old one as superseded. The old reasons are what stop somebody from making the same mistake again.

## Not everything needs all four

- **One team, and easy to undo:** just do it.
- **One team, and hard to undo:** write a decision record.
- **Several teams:** write an RFC first, then a decision record.
- **Costly, risky or permanent:** take it to the review board as well, and go early.

If every small choice needs a meeting, people will stop telling you about their choices.

## How to tell whether it's working

- You can find out why something was done without asking the person who did it.
- People bring half-finished ideas to a review, because it helps.
- A review ends with better ideas and not only a yes or a no.
- An answer comes in days.

If you have none of this today, start with decision records. They cost an hour each, and nobody has to give permission.

## Where to go next

- [Writing ADRs and RFCs](../../guides/architecture-and-design/decision-records.md)
- [Running a review board](../../guides/architecture-and-design/architecture-review-board.md)
- [Vision and principles](../../handbook/02-architecture-vision-and-principles.md), in the Architecture Handbook
