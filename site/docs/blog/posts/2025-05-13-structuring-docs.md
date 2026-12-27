---
date: 2025-05-13T09:03:00
authors:
  - markbac
categories:
  - Docs as Code
slug: structuring-docs
---

# Structuring Docs for Complex Systems: Layered, Flexible, and Discoverable

I've seen product specs left in project folders, and firmware notes mixed in with a customer's settings. I've watched developers search three systems to find out how one thing works. The information was there. Nobody could find it.

<!-- more -->

[The last post](2025-05-13-scoping-docs.md) was about what belongs to the system, the product and the project. This one is about where to put it, so that people can find it.

## One source, or several?

| | Everything in one repository | A repository for each part |
| :--- | :--- | :--- |
| **Good for** | Linking and searching | Clear ownership |
| **Trouble with** | Growing into a heap | Seeing the whole picture |
| **What helps** | A top-level folder for each owner | One site that gathers them all together |

Follow whatever your code does. Documents that live a long way from the code don't get updated with it.

## Folders that say who looks after them

```plaintext
docs/
├── index.md       start here
├── product/       what it is          (product team)
├── system/        how it fits together (architects)
├── projects/      what differs for each customer (delivery teams)
├── adr/           what we decided     (everyone)
└── support/       what to do when it breaks (operations)
```

Put a short `index.md` in each folder. It should say what's here, what isn't, and who to ask. That one page saves more time than any other.

Two or three levels are enough. If a page is six folders deep, nobody will find it by browsing.

## Decide what lives where

You don't have to choose between Git and SharePoint. You do have to choose for each kind of document.

| Document | Where it lives |
| :--- | :--- |
| Designs, decisions, interfaces, tests | Git, beside the code |
| Contracts, schedules, handover packs | SharePoint |
| An interface that a customer needs in Word | Git, with a copy made automatically |

Never let the same document be edited in both.

## Three ways in

People look for things in different ways, so give them all three:

```mermaid
flowchart LR
    M["Browse<br/>the menu"] --> P["The page"]
    S["Search"] --> P
    L["Follow a link<br/>from another page"] --> P
```

For search, titles matter most. "Updating the firmware over the air" will be found. "Design notes v2" won't.

## Test it

Ask somebody from another team to find three things: how to run it, why you chose that database, and who to ask about the payment part. Watch, and don't help. Wherever they get stuck is what to fix next.

---

Next in the series: [Key Artefacts Across the Stack: What to Write and Why](2025-05-15-key-artefacts.md)
