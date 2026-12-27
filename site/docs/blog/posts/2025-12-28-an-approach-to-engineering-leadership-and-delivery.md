---
date: 2025-12-28T09:00:00
authors:
  - markbac
categories:
  - Team
  - Engineering practice
slug: an-approach-to-engineering-leadership-and-delivery
---

# An Approach to Engineering Leadership and Delivery

When projects go wrong again and again, it's rarely because people are lazy or not good enough. More often, they're good people in a system that makes good work hard. That makes the system the leader's job.

<!-- more -->

This is a short version of what I believe about leading engineers. The long version became a book, [*Firmitas*](../../firmitas/index.md).

## Eight ideas

| Idea | What it means on a Tuesday | More in *Firmitas* |
| :--- | :--- | :--- |
| **The system shapes the result** | When something fails twice, change what caused it | [Chapter 6](../../firmitas/part-1-why-programmes-fail/06-engineering-is-a-systems-discipline.md) |
| **Explain, and then let go** | Say why it matters and where the limits are, and let the team choose how | [Chapter 7](../../firmitas/part-2-the-framework/07-leadership-owns-the-system.md) |
| **People have limits** | Nobody does their best work on four projects at once | [Chapter 17](../../firmitas/part-2-the-framework/17-teams-distributed-ownership-and-capability-risk.md) |
| **Architecture is there to help delivery** | A good design lets you change one part without touching the rest | [Chapter 13](../../firmitas/part-2-the-framework/13-architecture-change-and-technical-debt-governance.md) |
| **Flow matters more than being busy** | Finish something before you start something else, and leave some room | [Chapter 12](../../firmitas/part-2-the-framework/12-slack-flow-and-why-efficiency-thinking-fails.md) |
| **Results matter more than output** | Ask what changed for the customer, not how much was shipped | [Chapter 21](../../firmitas/part-3-making-it-stick/21-anti-patterns-and-measuring-what-matters.md) |
| **Bad news must travel** | Thank the first person to say "this is late" | [Chapter 4](../../firmitas/part-1-why-programmes-fail/04-what-the-system-did-with-the-information.md) |
| **Leaders answer for the health of it all** | Constant urgency is a fault to be fixed, not a sign of commitment | [Chapter 19](../../firmitas/part-3-making-it-stick/19-the-leader-who-has-to-change.md) |

## Who does what

Leaders look after the system. Engineers look after the work inside it.

```mermaid
flowchart LR
    subgraph L["Leaders"]
        A["Purpose<br/>and limits"]
        D["Fix what gets<br/>in the way"]
    end
    subgraph E["Engineers"]
        B["Decide how,<br/>and build it"]
        C["Say what they<br/>found out"]
    end
    A --> B --> C --> D --> A
```

If leaders reach into the work, people stop deciding for themselves. If they ignore the system, everybody pulls in a different direction.

## When two good ideas clash

These ideas get in each other's way, and no rule will settle it for you. What matters is that you choose on purpose, and say why.

| The pull | How I'd lean |
| :--- | :--- |
| **Freedom or consistency?** | Let teams choose, unless the choice makes work for another team |
| **Speed or a steady pace?** | A sprint now and then is fine. If it's every month, there's too much work |
| **My team or everyone?** | Judge it by what the customer gets at the end |
| **One tool or many?** | Agree on one where it saves trouble or risk. Otherwise, let it go |

## Where to start

Don't try to change everything. Begin with the first of these, and only move on when it holds.

1. Make the purpose clear, and who decides what.
2. Find the longest wait in the work, and shorten it.
3. Connect the plans to what the business needs.
4. Keep asking what you've learned.

It'll be slow and uneven. If trust is low or the old problems run deep, start there, because nothing else will stick until you do.

## Supporting bibliography

* The Deadline: A Novel About Project Management – Tom DeMarco
* How to Measure Anything – Douglas W. Hubbard
* Thinking in Systems – Donella Meadows
* Why Motivating People Doesn’t Work... and What Does – Susan Fowler
* Turn the Ship Around! – L. David Marquet
* Extreme Ownership – Jocko Willink & Leif Babin
* Reinventing Organizations – Frederic Laloux
* Team of Teams – General Stanley McChrystal
* Drive – Dan Pink
* Start With Why – Simon Sinek
* Leaders Eat Last – Simon Sinek
* The Infinite Game – Simon Sinek
* The Mythical Man-Month – Frederick Brooks
* Peopleware – Tom DeMarco & Timothy Lister
* Waltzing with Bears: Managing Risk on Software Projects – Tom DeMarco & Timothy Lister
* Slack: Getting Past Burnout, Busywork, and the Myth of Total Efficiency – Tom DeMarco
* Software Architecture: The Hard Parts – Neal Ford, Mark Richards, Pramod Sadalage & Zhamak Dehghani
* Building Evolutionary Architectures – Ford, Parsons, Kua
* Fundamentals of Software Architecture – Mark Richards & Neal Ford
* A Philosophy of Software Design – John Ousterhout
* Software Systems Architecture – Rozanski & Woods
* Team Topologies – Matthew Skelton & Manuel Pais
* Accelerate: The Science of Lean Software and DevOps – Nicole Forsgren, Jez Humble, Gene Kim
* The DevOps Handbook – Gene Kim, Patrick Debois, John Willis, Jez Humble
* The Art of Scalability – Martin Abbott & Michael Fisher
* Managing the Design Factory – Donald G. Reinertsen
* Principles of Product Development Flow – Donald G. Reinertsen
* Docs Like Code – Anne Gentle
* Communication Patterns – Jacqui Read
* The Agile Manifesto
* The Five Dysfunctions of a Team – Patrick Lencioni
* Radical Candor – Kim Scott
* The Manager’s Path – Camille Fournier
* An Elegant Puzzle: Systems of Engineering Management – Will Larson
* Team Geek – Brian W. Fitzpatrick & Ben Collins-Sussman
* Managing Humans – Michael Lopp

*This was once a much longer post. Its ideas grew into [Firmitas](../../firmitas/index.md), which is a better place for the detail.*
