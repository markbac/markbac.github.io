---
title: "Chapter 5: Beauty Is Clarity, Simplicity, and Maintainability"
---

# Chapter 5: Beauty Is Clarity, Simplicity, and Maintainability

A good toolbox is not pretty. But open one that belongs to a careful person, and you can see at once where everything goes. You could use it yourself. You could put it back as you found it.

That is the kind of beauty that this book means. **Something is beautiful if other people can understand it, use it, and look after it.**

Part One has shown three ways to lose it. Small exceptions pile up (Chapters 1 and 2). Parts become hard to use (Chapter 3). And the workplace wears people out (Chapter 4). This chapter gives you a test for it, and twelve principles to protect it.

---

## The Monday morning test

Choose something that your team looks after. Give it to a capable colleague who did not make it, at nine o'clock on Monday morning. See how they get on.

```steps cols=4
09:00 | They open it for the first time | blue
09:45 | They can say what it does, and what they need not worry about | blue
10:30 | They have made a small change, and checked that it works | green
Then | They leave it a little clearer than they found it | #534AB7
```
[[CAPTION:Figure]] The times are for a small part of something. Give a large one longer.

If they manage it, the thing is beautiful, however plain it looks. If they have to telephone the one person who understands it, it is not, however clever it is.

This does not mean polishing for ever. A plain thing that nobody needs to touch can stay as it is. Spend your care where people have to work every day.

---

## Three layers

Like the other two books, this one keeps three things apart.

```target
Philosophy | Twelve principles. They do not change | navy
Framework | Ways to apply them. They change slowly | blue
Process | How you do it week to week. It is up to you | green
```
[[CAPTION:Figure]] The principles are at the centre. Each ring has to respect what is inside it.

You can use any tools and methods that suit you. If they make things harder to understand, they have broken the philosophy, and it does not matter how modern they are.

---

## The twelve principles

These began in engineering, and some of the names show it. The words underneath apply to most kinds of work. Appendix A has the same list, for use in reviews.

### Principle 1: Beauty in engineering is ease of understanding by all, clarity of interfaces, simplicity, and maintainability

Things are read, repaired and changed far more often than they are made. Design for the person who comes next, and not to impress. Add nothing without a reason, and do not leave nasty surprises.

### Principle 2: Conceptual integrity requires narrow, timeless interfaces hiding deep modules

A good part does a great deal and asks very little of you. Keep the way in small and steady, and keep the detail inside. When inner details leak out, every change spreads.

### Principle 3: Hardware, mechanics, firmware, software, and manufacturing are one coupled system

The customer gets one thing, however many teams made it. Bring everybody together before the choices that are hard to change. Otherwise the last team has to work round what the first team decided.

### Principle 4: Tame variant sprawl through orthogonal capability primitives, never ad-hoc forks

Success brings customers who each want something different. Find the few ways in which they really differ, and make those into settings. Do not make a new copy for each one.

### Principle 5: Adopt new technology only when it provably solves a real problem and lowers long-term lifecycle cost

Something ordinary that everybody understands beats something exciting that nobody does. New tools can earn a place. Ask for evidence that they solve a problem that you have, and that they will cost less over the years.

### Principle 6: Direct refactoring with empirical forensics, not aesthetic guesswork

Not every mess matters. Look at the records to see what people change most often and what breaks. Tidy that, and leave the quiet corners alone.

### Principle 7: Fast, deterministic verification from host simulation to hardware-in-the-loop is the backbone of fearless change

People only tidy when it is safe and quick to check that nothing broke. Give them a check that takes seconds and gives the same answer every time. Keep the slow, realistic tests for the end.

### Principle 8: Systems must explain themselves under fault in the factory and the field

When something fails, it should say what happened. A silent failure takes days to find, and it may never be found. Design the explanation in from the start.

### Principle 9: Standards, living models, and tools must reduce day-to-day friction or they become shelfware

A rule or a document earns its place if it makes the work easier. Keep it next to the work, and let a machine check whatever a machine can. If nobody opens it, it is not a standard.

### Principle 10: Team boundaries and toolchains must fit human cognitive load

There is a limit to what a group of people can hold in their heads. Give each team something whole, and small enough to understand. The shape of your teams will become the shape of what you make.

### Principle 11: Technical leadership is dual systems thinking - stewarding both the system you build and the system you work in

A leader looks after two things: what is being made, and the place where it is made. Rewards, habits and pressure shape the work as much as skill does. Lead by thinking aloud with people, and not by sending orders.

### Principle 12: Enduring craft requires uninterrupted deep work, psychological safety, and barrier-removing management

Careful work needs quiet time, and people who can speak up safely. Meetings do not mend a muddled design. Protect the time, keep the people who know, and clear the way for them.

---

## Where they came from

Each principle answers something that went wrong in the last four chapters.

| Principle | What went wrong in Part One |
| :---- | :---------------------------------------------------------- |
| **1** | Clever shortcuts that only one person could follow (Chapters 1 and 2) |
| **2** | Secrets that leaked, so that one change broke things in other places (Chapters 1 and 3) |
| **3** | A wire that moved, and nobody told the others (Chapters 1 and 3) |
| **4** | Twenty-nine special cases that nobody could test together (Chapters 1 and 2) |
| **5** | New tools bought to solve a problem that was not about tools (Chapters 3 and 4) |
| **6** | The urge to rewrite everything, or to ignore the worst part (Chapters 1 and 2) |
| **7** | A four-hour wait to test a small change (Chapter 1) |
| **8** | Faults that needed six experts on a call (Chapters 1 and 3) |
| **9** | A ninety-page standard that nobody had opened (Chapters 1 and 4) |
| **10** | Two people who had to know everything (Chapters 1 and 4) |
| **11** | Designs drawn a long way from the people who had to use them (Chapters 2 and 4) |
| **12** | Broken days, and good people leaving (Chapters 1 and 4) |

[[CAPTION:Table]] The twelve principles, by number, and the damage behind each one.

You do not need all twelve at once. Pick the one that would have helped you most last year.

---

## Try it on your own work

1. What would fail the Monday morning test? What would pass?
2. Which principle would save your team the most time?
3. Which one do you break when you are in a hurry?

This is the end of Part One. Part Two starts with the most useful skill of all: making a part that is easy to use and easy to change.
