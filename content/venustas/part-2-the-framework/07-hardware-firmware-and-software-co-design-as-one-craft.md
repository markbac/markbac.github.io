---
title: "Chapter 7: Co-Design: Shape Together What Must Work Together"
---

# Chapter 7: Co-Design: Shape Together What Must Work Together

A couple are having a bathroom refitted. The tiler finishes on Tuesday, and the work is beautiful. On Wednesday the electrician arrives and asks where the cable for the mirror light comes through the wall.

Nobody did a bad job. The tiler tiled well and the electrician knows the regulations. But each planned their own part, and the wall belongs to both of them. A question that would have taken a minute on Monday now costs a day, a box of tiles and an argument.

Work goes wrong at the joins far more often than in the middle. This chapter is about designing the joins on purpose, with the people on both sides in the room.

---

## The wall between teams

Most organisations pass work along a line. One group finishes its part, hands it over with a document and a cheerful *"you can sort out the rest"*, and moves on. The next group does the same.

Each handover hides a decision that the receiving side would have made differently. By the time they find out, changing it is expensive, so they work round it. The workaround then becomes something that the next group has to work round. Chapter 1 showed where that leads: one small change made on one side of a wall, and three teams quietly compensating for it years later.

```mermaid
flowchart LR
    subgraph together["Shaped together"]
        A2["First team"] <--> J["The joins,<br>agreed early"]
        B2["Second team"] <--> J
        C2["Third team"] <--> J
    end
    subgraph line["Passed along a line"]
        A1["First team<br>finishes"] --> B1["Second team<br>works round it"] --> C1["Third team<br>works round that"]
    end
    style J fill:#E1F5EE,stroke:#0F6E56,color:#085041
```
[[CAPTION:Figure]] Handing work along a line stores up workarounds. Agreeing the joins first removes the need for them.

Co-design does not mean that everybody designs everything. It means that the people on each side of a join agree what happens there, before either side builds up to it.

---

## Agree the hard things first

Some decisions are easy to change later. The colour of the bathroom paint can wait. Others set hard, like the position of a pipe.

So sort the decisions by how hard they are to undo, and start with the hardest. For each one, ask who will have to live with it, and bring those people in now. An hour of their time at this point is the cheapest hour in the whole job.

```timeline
Before work starts | A conversation | Move the cable on the drawing | green
While work is under way | A disruption | Stop, take some tiles off | amber
After it is finished | A repair | Break the wall and tile again | red
In daily use | A workaround | Buy a lamp and live with it | red
```
[[CAPTION:Figure]] The same mistake, found at four different times.

---

## Write the agreement down once

A shared understanding fades quickly unless it is written down. A useful agreement about a join is short. It answers four questions:

1. **What passes across?** Be exact. Say which units, which date format, and what a blank means.
2. **What can each side rely on?** Say how quickly, how often and how good.
3. **What happens when something goes wrong?** Say who notices, who is told, and what the other side does in the meantime.
4. **How will we change this?** Say how much notice each side gets.

Keep one copy that both sides use. Two copies will disagree within a month. Then test the agreement with something real, because a document that nobody has tried is only a hope.

---

## Leave a kindness for the next person

A thoughtful plumber fits a valve where a hand can reach it, and labels it. It costs almost nothing at the time, and it saves a flood ten years later.

Ask the people who come after you what would help them. They often want something small: a label, a spare connection, a way to see what is happening inside, a way to switch one part off without stopping everything. They cannot add these later. You can, today.

---

## An engineering example

In 1999 NASA lost the Mars Climate Orbiter as it reached Mars. The [investigation](https://llis.nasa.gov/llis_lib/pdf/1009464main1_0641-mr.pdf) found that one piece of ground software gave its results in imperial units, while the software that used them expected metric.

The agreement between the two sides was not missing. The written specification asked for metric. But the team had not been properly trained to test that software from end to end, and people who saw odd differences in the navigation figures reported them only informally.

Both teams could do the sum. The spacecraft was lost at the join.

---

## Where to start on Monday

1. Pick one handover that regularly causes trouble.
2. Put one person from each side in a room for an hour. Ask each: *"What do you wish they knew?"*
3. Answer the four questions above on a single page.
4. Try the agreement with one real piece of work, and correct the page.

Chapter 8 takes the same idea to the people who are most often left out of the room: those who make the thing, fit it and mend it.

For connected products, the [interfaces and co-design guideline](../../guidelines/interfaces-and-co-design.md) has the detail on circuit boards, firmware and messages to the cloud.
