---
title: "Chapter 4: What the System Did With the Information"
---

# Chapter 4: What the System Did With the Information

A smoke alarm goes off in a shared office. Someone from facilities silences it and logs the event. A manager asks for a report. Everybody assumes that somebody else is looking for the fire.

Nothing was wrong with the alarm. The building simply had no way to turn a warning into an action.

The programme in Chapter 1 had its warning at week three. It was accurate, specific and early, and it was given to the people who had the authority to act. The usual remedies, such as better templates, clearer escalation rules and more frequent reviews, are all ways to make the alarm louder. They do not answer the useful question: *why did nobody act on what they had already heard?*

The answer is not one person or one cause. It is six systems that worked together.

---

## What a system is

A system is a set of parts that affect each other: people, rules, rewards, tools and limits. What it produces comes from how the parts interact, not from any one of them.

A traffic jam is a good example. Nobody in it is trying to cause one, and each driver is behaving sensibly. Replace any driver, and the jam is still there.

This is why changing one part so often changes nothing. Put a new form into an organisation that files its old forms unread, and the new form is filed unread too. It is also why it helps to ask *"what made this the sensible thing to do?"* before asking *"who did this?"*

---

## The six systems

Each system below comes with a question that you can ask about your own organisation, and with what it did to the warning in Chapter 1.

### 1. Human: is it safe to say?

The human system is trust, motivation, fear and habit: how people really behave, whatever the organisation chart says.

People do what the system around them makes sensible. If bad news brings blame, they soften it. If raising a problem takes weeks and settles nothing, they make their best guess and carry on.

*In Chapter 1*, the lead engineer spoke plainly, which took some courage. The board then did what boards there always did with a risk register: it asked for mitigation plans and moved on. Later, the firmware team guessed at an unclear specification, because waiting for an answer had already failed twice. Each choice made sense to the person who made it.

### 2. Organisational: can the people who know decide?

The organisational system settles who may decide what, how money is released, and how success is judged.

A common fault is that the people with the authority do not have the knowledge, and the people with the knowledge do not have the authority. This book calls it the **authority-experience gap**. The more layers there are between the two groups, the wider it grows.

*In Chapter 1*, the team knew that three decisions were urgent and could not make them. The board could make them and did not know that they were urgent. To the board, not deciding looked like a neutral act. It was a choice, and it had a price.

### 3. Socio-technical: do our tools ask for decisions?

The socio-technical system is where people and tools meet: registers, reports, dashboards and the routines around them.

A tool can *describe* or it can *prompt*. A bathroom scale describes. An alarm clock prompts. Many risk registers are bathroom scales. They show that risk is being recorded, and they never say, *"Nobody has decided this, and Friday is the last day it will help."*

*In Chapter 1*, all three red risks had mitigation plans, so the summary that the board read showed amber overall. Each plan depended on a decision that nobody had made, and nothing in the report said so. The green task list was accurate too. It counted finished tasks, and it was not built to say whether the programme was healthy.

### 4. Delivery: how soon do we find out?

The delivery system is how work moves from an idea to a result. It covers the size of each piece, the handovers, and the time it takes to learn that something is wrong.

A tailor who fits a jacket while it is still pinned can move a seam. A tailor who waits until it is finished can only apologise. Large pieces of work and late testing mean finding out on the wedding day.

*In Chapter 1*, firmware was written against the whole specification at once, and nothing was joined together until late. A misunderstanding that would have been a small correction in week four became six weeks of rework, because so much had been built on top of it.

### 5. Technical: what are we assuming?

The technical system is the thing being built and the way its parts depend on each other.

Every design rests on assumptions: that this part will do, that this connection will not change. An assumption is not a fault. An assumption that nobody has written down is a risk that nobody is watching.

*In Chapter 1*, the design leaned on a supplier's component that was assumed to be suitable. When it turned out not to be, the change spread into parts that were already finished and tested, because they had been built to fit it. The cost was recorded as a delivery problem. It had begun as an untested design decision.

### 6. Economic: what does the money reward?

The economic system is prices, penalties, budgets and bonuses, and what they quietly encourage.

People follow the money even when nobody mentions it. A fixed price with penalties makes reporting a risk feel expensive and hiding it feel free, at least for now. A target for one department can be met by moving the cost to another.

*In Chapter 1*, holding the date was rewarded, and questioning it was not. When the bill came, the rework and the redesign were recorded as delivery costs. No account had a line for *"decision not made in week three"*, so nobody saw what that decision had cost.

---

## Why fixing one is not enough

The six systems hold each other in place.

```cycle
Economic | Hiding risk feels free | amber
Human | Honesty feels costly | red
Socio-technical | Reports do not ask for decisions | blue
Organisational | Those who can decide do not know they must | purple
Technical | Assumptions go untested | green
Delivery | Problems surface late, and cost more to admit | grey
```
[[CAPTION:Figure]] How the six systems feed each other. This is the main route round. There are others.

Improve the risk register and leave the fear in place, and the new register will be politely filled in with safe answers. Give engineers more authority and leave the penalties as they are, and the pressure to stay quiet remains. One improvement on its own is slowly pulled back to where it started.

That is not a reason to give up, or to change everything at once. It is a reason to look at what surrounds a change before you make it. Pick the improvement you want, then ask which of the other five systems will push back, and deal with that one too. Chapter 20 comes back to all six systems as a readiness check.

---

An organisation that has been through all this usually tries to learn from it. Chapter 5 looks at why it so often learns the wrong thing.
