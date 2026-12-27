---
date: 2025-05-15T09:09:00
authors:
  - markbac
categories:
  - Docs as Code
slug: docs-in-agile
---

# Making Docs Part of Your Agile Workflow

Nobody's chart goes down when a document is out of date. So unless writing things down is part of the work, it gets left until the end, and then it doesn't happen.

<!-- more -->

## Tie each document to a piece of work

If you use a planning tool such as Jira or Azure DevOps, let it point to the documents, and let them point back.

```mermaid
flowchart LR
    F["Feature:<br/>change settings<br/>from the phone"] --> R["RFC:<br/>how should<br/>it work?"]
    R --> A["ADR:<br/>use MQTT"]
    A --> S["Story:<br/>handle it on<br/>the device"]
    S --> P["Pull request:<br/>code and docs<br/>together"]
```

Two links are enough: one from the feature to the decision, and one from the pull request to both. In a year, somebody can start from a line of code and find out why it's there.

## Small habits, in meetings you already have

| When | What to do |
| :--- | :--- |
| **Planning** | Ask "will we need to explain this to anybody?" If so, make it part of the job, with a name beside it |
| **Building** | Create the empty page on the first day, and fill it in as you go |
| **Review** | Look at the document in the same pull request as the code |
| **Demo** | Show the page as well as the feature |
| **Retrospective** | Ask "what did we have to explain twice?" |

## When should a document hold up a merge?

This one causes arguments, so agree on it early. I use one rule:

> Hold up the merge if a document that others rely on is missing or wrong, such as an interface or a decision. Don't hold it up for wording.

If wording holds things up, people will learn to leave the documents out.

## Let the computer check the dull parts

Broken links, bad formatting and missing owners can all be checked on every change. Then people can use their time on the only question that matters: is it true? There's a set of tools in [Building a docs-as-code stack](2025-05-15-docs-as-code-tools.md).

## When other people need Word

Some readers will never open your code. Keep one source, and make the Word or PDF copy from it automatically. Put the date and version on the copy. If people edit the copy, you'll soon have two versions of the truth.

## A definition of done that people will follow

- [ ] If we made a decision that will be hard to undo, it's written down.
- [ ] If we changed something that others rely on, its page is right.
- [ ] Somebody else could run it from what we've written.

Three lines get read. Twelve get ticked without looking.

---

Next in the series: [Living Architecture: Keeping Documentation Relevant Over Time](2025-05-15-living-architecture.md)
