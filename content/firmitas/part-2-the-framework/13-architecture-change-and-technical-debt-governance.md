---
title: "Chapter 13: Architecture, Change, and Technical Debt Governance"
---

# Chapter 13: Architecture, Change, and Technical Debt Governance

In a house, you can move a sofa this afternoon and a wall next month. Moving the drains means digging up the floor. A good builder knows which is which before pouring the concrete, and spends the planning time there.

Every piece of work has its sofas and its drains. The **architecture** is the set of choices that are hard to change later: how the thing is divided up, and how the parts join.

This chapter covers three subjects that are usually kept apart. They are the shape of the work, the shortcuts taken along the way, and the changes that arrive in the middle. They belong together, because all three decide the same thing: **how easily you can change your mind later, and what it will cost**.

*Venustas* covers how to design something well. This chapter covers what a leader needs to keep under control.

---

## The shape of the work decides its speed

A wedding has a caterer, a florist and a band. If each one needs only a time and a place, they can all work at their own pace. If the band needs the caterer's power supply, and the florist needs the band's stage, every small change means ringing all three.

The same is true of any large job.

- **Tangled parts need meetings.** When one part cannot change without the others, a small job turns into a negotiation.
- **A join that nobody describes becomes a guess.** The kitchen fitter assumes that the electrician will move the sockets, and the electrician assumes the opposite. Nobody finds out until the units are on the wall.
- **A good join contains the risk.** If you are unsure about one supplier, keep that part separate and easy to swap. When it goes wrong, only one part has to change.

When a team seems slow, look at the shape of its work before you question its effort. It may be paying for a tangle every day.

---

## Decide the hard things early and the rest later

There are two ways to get the timing wrong. One is to decide everything at the start, before anyone knows enough. The other is to decide nothing, and let a hundred small choices set hard into a shape that nobody picked.

Sort your decisions by how hard they are to undo.

| Kind of decision | House example | When to make it |
| :--- | :--- | :--- |
| Very hard to undo | Where the drains go | Early, with care, after testing what you are unsure of |
| Costly to undo | Where a wall goes | When you know enough, but before others build on it |
| Easy to undo | Where the sofa goes | As late as you like, by whoever is closest |

[[CAPTION:Table]] Spend your planning time on the decisions that are hard to undo.

---

## Write down why

You buy a house and find a step in the middle of the hall. It looks pointless. Is it a mistake, or is it holding something up? With no record, you either leave it alone for ever, or take it out and find out the hard way.

When you make a decision that will be hard to undo, write half a page at the time. Answer five questions.

1. What did we decide?
2. What was true at the time that pushed us this way?
3. What else did we consider, and why did we reject it?
4. What does this make easier, and what does it make harder?
5. What would make us look at it again?

Engineers call this an **architecture decision record**, or ADR. Appendix C has a template. It takes about twenty minutes to write, and it saves the next person from guessing.

Do the same for the joins. Agree in writing what passes between two parts, and who may change it. Engineers call that an **interface control document**, or ICD.

Keep both with the work itself, and update them when the work changes. A description that lives somewhere else is soon out of date, and then it does harm.

---

## Treat every shortcut as a loan

Everybody takes shortcuts, and often they are right. You put a bucket under the leak because the guests arrive in an hour. The trouble starts when the bucket is still there next year, and nobody remembers why the ceiling is soft.

Ward Cunningham compared this to borrowing money. You get something now, and you pay interest until you repay it. The interest is all the extra work that the shortcut causes. The usual name is **technical debt**.

A loan is fine when you chose it. A loan that nobody mentioned is a different matter. So there are two kinds:

- **Deliberate debt** is a shortcut that you chose, for a reason, and wrote down.
- **Accidental debt** is everything else: the corners cut under pressure that nobody recorded.

You reduce accidental debt by giving people time to finish properly, and by having somebody else look at the work. You manage deliberate debt with four conditions.

```steps cols=4
Limited | You know exactly what the shortcut covers, and it cannot spread | blue
Priced | You know what it costs to put right, and what it costs to live with | blue
Dated | There is a date to repay it, and time set aside | amber
Agreed | The person who benefits has signed for it too | green
```
[[CAPTION:Figure]] Four conditions for a shortcut. If one is missing, you do not have a loan. You have a leak.

The fourth condition is the one that people skip. An engineer who quietly cuts a corner to meet a date has borrowed on the organisation's behalf without telling it. The person who wanted the date should know what it cost.

Watch the third one as well. A list of two hundred shortcuts that never get any time is not being managed. It is only being typed up.

### Some debts matter more than others

| Kind of debt | What it looks like | What to do |
| :--- | :--- | :--- |
| **Planned** | A quick version, built to test an idea | Fine. Book the time to replace it straight after the test |
| **Small and local** | A rough edge that only one team feels | Let that team clear it within a few weeks |
| **Spreading** | Every job now takes longer because of it | Raise it as a risk, and fund the repair |
| **Inherited** | Problems that came with something you took over | Look for them at the start, and price them into the plan |

[[CAPTION:Table]] Four kinds of debt, and how to treat each one.

---

## Let change in through the right door

Halfway through a job, somebody will want something different. That is normal. Work is not harmed by change itself. It is harmed when changes pile in, nobody adds up what they cost, and the date stays the same.

Changes come in three kinds, and each needs a different response.

```mermaid
flowchart LR
    C{"What kind of<br>change is it?"} -->|"We learned something"| L["Update the plan<br>and carry on"]
    C -->|"Somebody wants more"| S["Check time, risk,<br>design and price"]
    C -->|"A join has to move"| A["Ask everybody<br>on both sides"]
    S --> N{"Worth it<br>this time?"}
    N -->|Yes| B["Agree a new plan"]
    N -->|No| R["Offer it in the<br>next version"]
    A --> B

    style C fill:#FAEEDA,stroke:#854F0B,color:#633806
    style L fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style S fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style A fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style N fill:#FAEEDA,stroke:#854F0B,color:#633806
    style B fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style R fill:#F1EFE8,stroke:#5F5E5A,color:#2C2C2A
```
[[CAPTION:Figure]] Three kinds of change, and the route each one takes.

- **You learned something.** A test showed that an assumption was wrong. This is good news, because you found out in time. Update the plan. If there is no spare time to absorb it, raise it as an issue.
- **Somebody wants more, or something different.** Never take this on in silence, however small it looks. Check what it does to the time, the risk, the design and the price. Then decide.
- **A join has to move.** Talk to everybody on both sides before you agree. Record the decision, and update the description of the join.

### Learn to say "not this time"

Saying yes to everything feels helpful. The cost falls on the people who were promised the first version on a certain date.

Try saying "yes, in the next version". It protects the promise that you have already made, and it tells the person asking that you listened. Late in the work, this should be your usual answer.

---

## An engineering example

This example is invented.

A team is building a door-entry system for flats. The card reader comes from a new supplier, and nobody is sure of it. The team keeps the reader separate, and writes one page about how it connects to everything else.

To show the client a working door in week eight, the team skips the part that handles a power cut. They write the shortcut down. It will take two weeks to put right, the date is week fourteen, and the client's project manager signs for it.

In week ten the company that makes the reader goes out of business. The team swaps it for another make in six days, because only one part has to change. In week eleven the client asks for a phone app. The team prices it at seven weeks, and offers it in the next version.

In week fourteen the power-cut work is done, because the time was already set aside.

---

## Try it on your own work

1. What are the drains in your current work? Did anybody choose them on purpose?
2. Which two parts always have to change together? What does that cost you?
3. Pick a decision from last year. Could a new person find out why it was made?
4. List the shortcuts that you know about. How many have a date and an owner?
5. What was the last change that you accepted without adding up its cost?

Chapter 14 puts these ideas in order, from the first conversation to the finished work.
