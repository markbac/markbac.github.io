---
title: C4 modelling for connected systems
---

# C4 modelling for connected systems

The C4 model is a way to draw a software system so that other people understand the drawing. Simon Brown created it. It has four levels, and each one zooms in on the one before.

It works well for connected products, because it gives hardware, firmware and cloud people one set of words. This guide shows how to use it for them.

```mermaid
flowchart LR
    A["1. Context<br/>Who uses it, and<br/>what's around it?"] --> B["2. Containers<br/>What are the<br/>big parts?"]
    B --> C["3. Components<br/>What's inside<br/>one part?"]
    C --> D["4. Code<br/>How is it<br/>written?"]
```

[[CAPTION:Figure]] The four levels. Most teams need the first two, and sometimes the third.

## The example

Every chapter draws the same product: a small battery-powered sensor that measures the air in a home. It sends readings to a cloud service, and people see them in a phone app. The product is made up, but it's like many real ones.

## The chapters

| Chapter | What you'll learn |
| --- | --- |
| [How C4 works](01-c4-model-foundations.md) | The levels, the words, and the one rule about arrows |
| [Diagrams as code](02-diagrams-as-code-tooling.md) | Mermaid, PlantUML and Structurizr, and which to choose |
| [System context](03-system-context.md) | Level 1: the product and everything around it |
| [Containers](04-container-diagrams.md) | Level 2: the parts that run or store something |
| [Components](05-component-diagrams.md) | Level 3: what's inside one part |
| [Structurizr](06-structurizr-dsl-reference.md) | Describing a system once, and getting every diagram from it |
| [Deployment and behaviour](07-deployment-and-dynamics.md) | Where the parts run, what happens in what order, and common mistakes |

[[CAPTION:Table]] The chapters of this guide.

**Start here:** read the first chapter, and then draw level 1 for something you work on. It takes about half an hour, and it nearly always starts a useful conversation.
