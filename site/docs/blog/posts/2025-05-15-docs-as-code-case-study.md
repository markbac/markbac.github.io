---
date: 2025-05-15T09:13:00
authors:
  - markbac
categories:
  - Docs as Code
slug: docs-as-code-case-study
---

# Case Study: Multi-Layer Docs-as-Code in Practice

One product platform. Shared firmware, shared software, and several projects that each use them a little differently. How do you document that without writing everything three times?

<!-- more -->

Here's a realistic example of how to lay it out, and what tends to go wrong.

## The problem

Every project uses the same bootloader and the same way of updating. But each has its own settings and its own connections to other systems. If each project copies the shared pages, the copies drift apart. If there are only shared pages, nobody can find out what's special about theirs.

## Shared pages, with a thin layer on top

```mermaid
flowchart LR
    C["Core<br/>firmware, tools,<br/>decisions"]
    A["Project A<br/>only what differs"] -->|links to| C
    B["Project B<br/>only what differs"] -->|links to| C
```

```plaintext
docs/
├── core/
│   ├── firmware/      bootloader, updates
│   ├── application/   commands, messages
│   └── adr/           decisions that affect everyone
└── projects/
    ├── alpha/         its interfaces and settings
    └── beta/
```

There's one rule: **a project page never repeats a core page. It links to it, and says only what's different.**

> This project uses the shared update process. The only change is that updates run between 02:00 and 04:00.

## A few facts at the top of each page

```yaml
title: "MQTT interface for Alpha"
owner: "integration-team"
component: "mqtt-gateway"
last-reviewed: "2025-03-01"
next-review: "2026-03-01"
```

A small script can read these and tell you which pages have no owner and which are due for a look. Don't add a field until something uses it.

## Readers who aren't in Git

Some people work in SharePoint, and that's fine. The build makes PDF and Word copies and puts them there, with the version and date in the footer. The copies are for reading. Changes go back to the source.

## What to take from it

| Do this | Because otherwise |
| :--- | :--- |
| Give every page an owner | Nobody notices when it stops being true |
| Link, don't copy | You fix a mistake in one place and leave it in two others |
| Keep diagrams as text | Only the person with the drawing file can change them |
| Export, and never edit the export | You have two versions, and both are half right |
| Start new pages from a template | Each one is laid out differently |

If you're starting from nothing, begin with the folders and the linking rule. The scripts can wait until you miss them.

---

Next in the series: [Building a Documentation Culture That Lasts](2025-05-15-documentation-culture.md)
