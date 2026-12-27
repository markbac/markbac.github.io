---
date: 2025-05-15T09:14:00
authors:
  - markbac
categories:
  - Docs as Code
slug: documentation-culture
---

# Building a Documentation Culture That Lasts

You can set up the tools in an afternoon. Getting people to keep writing after the first month is the hard part.

<!-- more -->

People write things down when three things are true: it's easy, it's useful to them, and somebody notices.

## Make it easy

Most people don't avoid writing because they're lazy. They don't know where it goes, how long it should be, or whether they're allowed to change it. So:

- Have one obvious place, and [templates](2025-05-15-templates-and-playbooks.md) for the common pages.
- Say that a short, rough page is welcome.
- Let anyone fix anything, with a quick check by one other person.

## Give each page an owner

"The team owns it" means that nobody does.

| Page | A sensible owner |
| :--- | :--- |
| How the whole system fits together | The architect or lead engineer |
| How one part works | Whoever leads that part |
| How to test it | The test lead |
| What to do when it breaks | Whoever gets the call |
| How to get started | The last person who joined |

The last one is my favourite. New people are the only ones who can still see what's confusing. Ask them to fix the page as they use it.

## Give people a ladder

```mermaid
flowchart LR
    A["Point out<br/>a mistake"] --> B["Fix<br/>a mistake"] --> C["Write<br/>a page"] --> D["Look after<br/>a section"] --> E["Help others<br/>to write"]
```

Somebody who'd never offer to "do the documentation" will happily fix a wrong port number. Thank them for it, and the next step is easier.

## Use it, in front of people

This does more than any policy. When someone asks a question, send the link. If there isn't a page, answer them, then write it down together. When people see that pages get used, they'll believe that writing one is worth the time.

## Notice it

If promotion only ever rewards new features, that's what you'll get. Mention good writing in reviews, and be exact: "Your notes meant that nobody had to ring you on holiday."

Be careful with targets, though. Count pages and you'll get pages.

## Throw things away

A wrong page is worse than no page, because it costs people their trust in the rest. Once a month, pick one page. Ask whether it's still true and whether anybody needs it. If the answer's no, delete it. It'll still be in the history.

---

Next in the series: [Templates, Starter Kits and Metadata Playbooks](2025-05-15-templates-and-playbooks.md)
