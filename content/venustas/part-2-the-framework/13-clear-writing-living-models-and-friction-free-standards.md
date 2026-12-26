---
title: "Chapter 13: Clear Writing, Living Models, and Friction-Free Standards"
---

# Chapter 13: Clear Writing, Living Models, and Friction-Free Standards

Try to explain, in five sentences, how the thing you are working on fits together. Say what it does, what it does not do, and what happens when it fails.

If that was easy, you understand it. If it was hard, the trouble is probably not your writing. Muddled writing usually comes from muddled thinking, and the page is where you find out. That makes writing a design tool, and a cheap one.

Yet most organisations have shelves of documents that nobody reads. Chapter 4 showed how they get there. The answer is not to stop writing. It is to write less, keep it true, and hold every page to one test:

> **Does this genuinely help people day to day, and does it make the work better?**

If it does, keep it close to the work and look after it. If it does not, shorten it until it does, or throw it away.

---

## Three things worth writing down

Do not write down what anyone can see by looking. Write down what they cannot see.

```mermaid
flowchart TD
    N["Someone new arrives"] --> Q1["Where am I?"] --> M["The map<br>One page, one picture"]
    N --> Q2["Why is it like this?"] --> D["The decisions<br>One page each"]
    N --> Q3["How do we do things?"] --> R["The rules<br>Few, each with a reason"]
    style M fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style D fill:#EEEDFE,stroke:#534AB7,color:#3C3489
    style R fill:#E1F5EE,stroke:#0F6E56,color:#085041
```
[[CAPTION:Figure]] What a newcomer asks, and the document that answers.

**The map.** One picture and a page of words that show the main parts, who uses them, and how they connect. Start with the view from far away. Add a closer view only where people get lost. A map that shows every paving stone is no use for finding the station.

**The decisions.** When you make a choice that will be hard to undo, write half a page: what the situation was, what you chose, what you gave up, and what would make you think again. Do not tidy these away later. If you change your mind, write a new one that points back to the old. In five years somebody will ask *"Why on earth is it like this?"*, and this page will save them from repeating your mistake or undoing your good sense.

**The rules.** Keep them few, and give every rule its reason. "Do not prop open the fire door" gets ignored on a hot day. "Do not prop open the fire door, because it keeps smoke out of the stairs for long enough to get everyone out" does not. People follow rules that make sense to them, and find their way round the ones that do not.

---

## Keep documents alive

A document that was right last year and is wrong today is worse than none, because people trust it. Three habits keep documents true:

- **Keep them beside the work.** If the instructions live where the job is done, they get noticed and corrected. If they live in a library, they go stale quietly.
- **Change them together.** When the work changes, the page changes on the same day, as part of the same job.
- **Let strangers test them.** Give the page to a newcomer and watch, without helping. Where they stop, the page is wrong.

---

## Let machines check the dull things

Nobody should spend a meeting discussing commas. If a computer can check a rule, let it, and let it do so while the work is being done. A spelling checker that underlines a word as you type is a help. A list of four hundred errors a fortnight after you finished is a punishment.

This is not mainly about saving time. People have only so much attention for each other's work. If they use it up on layout, none is left for the question that matters: *is this a good idea, and will the next person understand it?*

---

## When a machine writes the first draft

> **Where the rest is:** *Firmitas* (Chapter 18) covers who is accountable for AI, *Utilitas* (Chapter 9) covers what it costs, and the [AI Engineering Playbook](../../ai-playbook/index.md) brings the three books together. This section is about keeping the result understandable.

AI tools produce text, plans and code in seconds, and most of it looks reasonable. The risk is not only that some of it is wrong. It is that there is so much of it. When ten paragraphs do the job of two, and nobody has cut them, the work slowly fills with material that no one has really read. Call it **comprehension bloat**.

Three rules keep it in check:

1. **Whoever submits it owns it.** "The AI wrote it" is not an answer. If you cannot explain a part, it is not ready.
2. **Cut before you share.** The first draft was free, so it is probably too long. Praise people for what they took out.
3. **Give the machine your rules too.** Tell it how you work, and check what it produces exactly as you would check a person's work.

---

## An engineering example

Chapter 9 described how one team replaced its special cases with settings files. Here is their record of that decision, in full:

> **Decision 14: settings instead of special cases**
>
> **Situation.** We have 29 special cases in the code and ship 22 versions. A new customer takes 30 weeks.
>
> **Choice.** Each customer's rules go in a small settings file, checked when it is loaded. Everyone gets the same software.
>
> **What we give up.** A little memory, and the freedom to make a quick exception for one customer.
>
> **Think again if** a customer needs the product to work in a different way, not only with different numbers.

It takes a minute to read. A newcomer who wonders why they cannot "just add a quick special case" has the answer, the reason, and the circumstances in which they would be right.

---

## Where to start on Monday

1. Pick one document that everybody is supposed to read, and ask three people when they last opened it.
2. Cut it to the parts they would miss.
3. Write down one recent decision on half a page, using the four headings above.
4. Find one thing that people correct by hand in each other's work, and let a tool do it.

Clear pages stay clear only if the people who look after them have room to think. Chapter 14 is about giving them that room.

For software and connected products, see the guidelines on [documentation](../../guidelines/documentation-as-code.md), [coding standards](../../guidelines/coding-standard.md) and [using AI agents](../../guidelines/ai-agent-usage.md).
