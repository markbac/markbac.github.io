---
title: "Chapter 1: The System That Slowly Froze"
---

# Chapter 1: The System That Slowly Froze

SignalCore-V3 was the most successful product in the division.

It is a small box that sits beside a railway line. It watches the motor that moves the points, checks that the heater works in winter, and raises an alarm if somebody opens the cabinet. After four years there were 45,000 of them, used by five railway operators. It had launched on time. It made a good profit. Three more operators were ready to buy.

Then one of the three asked for a small addition: a second type of sensor, for older motors, and a secure copy of the alarms sent to their security team.

In Year 1, a change of that size had taken three engineers five weeks.

This time the team worked it out carefully, and gave an honest range. It would take **22 weeks if all went well, 30 weeks most likely, and 44 weeks if it went badly**. It would need eleven people.

The commercial director read the page twice. Nobody was exaggerating, and nobody was hiding anything. The product had frozen solid, and this was the first time that anybody had written it down.

---

## Nobody did anything stupid

It would be easier if there had been one bad decision. There was not. Each step looked sensible on the Friday afternoon when somebody took it.

### Year 2: one small exception

The second operator wanted the heater to come on at a different temperature. There was a tidy way to do this, which was to make the temperature a setting. It would have taken a few days. The bid was due, so an engineer added a special case: *if this is Operator Two, do this instead.* It worked, and it shipped on Friday.

It is like a family recipe with a note in the margin: "less salt when Gran visits". One note is no trouble.

Over the next two years came twenty-eight more. Some were for customers, some for countries, and some for parts that had been swapped when the usual ones ran out. By then there were twenty-two different versions of the software in use. A repair to one of them would break four others, and nobody had looked at those four for eight months.

### Year 3: a wire moves

An electronics engineer needed space on the board, and moved one connection. The drawing was updated and saved in a shared folder. Nobody told the software team, because there was no agreed way to do it.

The software engineers noticed that something had changed, and found a way round it. Their way round made the box lose a few readings in very cold weather. The team that ran the central system noticed odd readings from some boxes. They added a filter to hide them.

Now three teams were joined by a secret that none of them had written down. If one of them changed anything nearby, something broke in another building. Every change needed six people on a call.

### Later in Year 3: rules that nobody reads

The department had a ninety-page standard and a design document. Both were in a folder. Neither had been opened for months, and the design still showed where the wire used to be.

There was no quick way to test a change, either. You had to load it onto a real box, and there were two in the laboratory. The wait was about four hours. So people stopped making small improvements, because each one cost an afternoon.

### Year 4: two people hold it all

By now only two people understood the whole thing: Claire, who led the software, and Tomas, who had designed the system.

Every question went to them. So did every fault, every bid and every new starter. They spent twenty-six hours a week on short calls. Neither had done any real design work for nine months.

Four weeks before the new customer's request arrived, Tomas quietly took a job elsewhere. Two weeks after that, Claire asked to move to another product. "Every change feels like walking through a minefield without a map," she told her director. "I am exhausted."

```timeline
Year 1 | 5 weeks | A normal change | green
Year 2 | First exception | One customer, one Friday | blue
Year 3 | A wire moves | Three teams share a secret | amber
Year 3.5 | Rules unread | Four hours to test anything | amber
Year 4 | 30 weeks | 29 exceptions, 22 versions, two people who know | red
```
[[CAPTION:Figure]] How SignalCore-V3 froze. The first and last cards are the same size of change.

---

## The warning was there all along

The numbers would have told the story, if anybody had plotted them. This is roughly what the same small change would have taken in each year.

```chart type=line title="Weeks to make the same small change" axis="weeks" colours=red values=last
series: Weeks
Year 1 | 5
Year 2 | 8
Year 3 | 16
Year 4 | 30
```
[[CAPTION:Figure]] Nobody measured it, so nobody saw it. The two middle figures are the team's estimates, made afterwards.

People had felt it. They said things like "that area is a bit tricky", and "ask Claire first". Each remark was a small reading from an instrument that nobody was watching.

---

## Why the first two books were not enough

SignalCore had a good deal going for it.

- **It kept its promises.** The team gave honest estimates, and felt safe to do so. That is *Firmitas*. (Not all of it. Book I also asks you to write down every shortcut, and to act when only two people understand something. Doing either would have sounded the alarm years earlier.)
- **It was worth having.** Customers wanted it, and it made money. That is *Utilitas*.

But an alarm is not a cure. You can have a perfect list of twenty-nine exceptions and still not know what to do about them. You need to know what a simple version would look like, and how to get there while customers are still using the old one.

That is what this book is about, and what SignalCore lacked:

| What went wrong | What was missing | Where to find it |
| :--- | :--- | :--- |
| Every part knew the secrets of the others | Parts that keep their workings to themselves | Chapter 6 |
| Every customer had a special case | Settings and building blocks in place of exceptions | Chapter 9 |
| The standards sat in a folder | Guidance that helps while you work | Chapter 13 |
| Two people carried everything | Shared understanding, and time to think | Chapters 14 to 16 |

[[CAPTION:Table]] Four things that SignalCore lacked, and where this book covers them.

---

## It is not only software

A school adds one exception to its timetable for one good reason, and after ten years nobody can change a lesson. A tax form grows a box each spring. A family business has a filing system that only one aunt understands.

In each case nobody was careless. Each step was small, and each had a reason. Success itself makes this worse, because the more people rely on something, the more they ask of it.

---

## Try it on your own work

1. Pick a small change that you make often. How long did it take three years ago, and how long now?
2. How many "except when" rules do you have? Who knows them all?
3. Is there somebody you always have to ask first? What happens when they are on holiday?
4. Which written rules does nobody read?
5. When did somebody last make something *simpler*?

Appendix E tells the rest of the story, and how the team put it right. First, Chapters 2 to 4 look at what causes the freezing, and Chapter 5 sets out the twelve principles that prevent it.
