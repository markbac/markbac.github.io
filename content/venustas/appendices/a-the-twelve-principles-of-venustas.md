---
title: "Appendix A: The Twelve Principles of Venustas"
---

# Appendix A: The Twelve Principles of Venustas

These are the twelve principles from Chapter 5, in the same words. Use them when you review a design, a standard or a plan to repair something old. The table at the end shows which chapters cover each one, and an early sign that it is being broken.

---

## The twelve principles

1. **Beauty in engineering is ease of understanding by all, clarity of interfaces, simplicity, and maintainability.** Things are read, repaired and changed far more often than they are made. Design for the person who comes next, and not to impress. Add nothing without a reason, and do not leave nasty surprises.
2. **Conceptual integrity requires narrow, timeless interfaces hiding deep modules.** A good part does a great deal and asks very little of you. Keep the way in small and steady, and keep the detail inside. When inner details leak out, every change spreads.
3. **Hardware, mechanics, firmware, software, and manufacturing are one coupled system.** The customer gets one thing, however many teams made it. Bring everybody together before the choices that are hard to change. Otherwise the last team has to work round what the first team decided.
4. **Tame variant sprawl through orthogonal capability primitives, never ad-hoc forks.** Success brings customers who each want something different. Find the few ways in which they really differ, and make those into settings. Do not make a new copy for each one.
5. **Adopt new technology only when it provably solves a real problem and lowers long-term lifecycle cost.** Something ordinary that everybody understands beats something exciting that nobody does. New tools can earn a place. Ask for evidence that they solve a problem that you have, and that they will cost less over the years.
6. **Direct refactoring with empirical forensics, not aesthetic guesswork.** Not every mess matters. Look at the records to see what people change most often and what breaks. Tidy that, and leave the quiet corners alone.
7. **Fast, deterministic verification from host simulation to hardware-in-the-loop is the backbone of fearless change.** People only tidy when it is safe and quick to check that nothing broke. Give them a check that takes seconds and gives the same answer every time. Keep the slow, realistic tests for the end.
8. **Systems must explain themselves under fault in the factory and the field.** When something fails, it should say what happened. A silent failure takes days to find, and it may never be found. Design the explanation in from the start.
9. **Standards, living models, and tools must reduce day-to-day friction or they become shelfware.** A rule or a document earns its place if it makes the work easier. Keep it next to the work, and let a machine check whatever a machine can. If nobody opens it, it is not a standard.
10. **Team boundaries and toolchains must fit human cognitive load.** There is a limit to what a group of people can hold in their heads. Give each team something whole, and small enough to understand. The shape of your teams will become the shape of what you make.
11. **Technical leadership is dual systems thinking - stewarding both the system you build and the system you work in.** A leader looks after two things: what is being made, and the place where it is made. Rewards, habits and pressure shape the work as much as skill does. Lead by thinking aloud with people, and not by sending orders.
12. **Enduring craft requires uninterrupted deep work, psychological safety, and barrier-removing management.** Careful work needs quiet time, and people who can speak up safely. Meetings do not mend a muddled design. Protect the time, keep the people who know, and clear the way for them.

---

## Where to find each one, and how to spot when it is broken

| Principle, in short | Where to read more | A sign that it is being broken |
| :----------------------------- | :------------------------ | :---------------------------------------- |
| **1.** Easy to understand | Chapters 1, 5, 6 and 13 | Only the person who made it dares to change it |
| **2.** Deep parts, small doors | Chapters 3 and 6 | You have to know how it works before you can use it |
| **3.** Design together | Chapters 3, 7 and 8 | One team keeps mending what another team decided |
| **4.** Settings, not exceptions | Chapters 1, 2 and 9 | The list of special cases grows every month |
| **5.** Proven before new | Chapters 3, 9 and 13 | New tools arrive faster than anyone can learn them |
| **6.** Tidy where it hurts | Chapters 2, 10 and 17 | Somebody wants to start again from nothing |
| **7.** Quick checks | Chapters 1, 11 and 17 | It takes an afternoon to check a five-minute change |
| **8.** Say what went wrong | Chapters 3 and 12 | Six people are on a call to find out what broke |
| **9.** Rules that help | Chapters 4 and 13 | The rules are updated the week before the audit |
| **10.** Teams that can cope | Chapters 4 and 14 | One small change needs four teams |
| **11.** Look after both systems | Chapters 4 and 15 | Slides from people who no longer do the work |
| **12.** Time and safety | Chapters 1, 4 and 16 | No free hour in the day, and good people leaving |

[[CAPTION:Table]] The twelve principles, the chapters behind them, and a sign to look for.
