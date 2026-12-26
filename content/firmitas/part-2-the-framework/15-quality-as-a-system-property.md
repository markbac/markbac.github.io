---
title: "Chapter 15: Quality as a System Property"
---

# Chapter 15: Quality as a System Property

A restaurant does not make good food by sending an inspector to each table. By then the plate is in front of the customer. The quality came from the ingredients, the recipe, a cook with enough time, and someone tasting the sauce while it could still be saved.

When something poor goes out of the door, it is easy to think that somebody did not care. Usually the people doing the work knew exactly where it was weak. They had no time to fix it, or nobody to tell, or they had told somebody and nothing happened.

That is why Principle 9 says that **quality comes from the whole system**. You cannot order it with a poster. You cannot hand it to a separate department. You get it by arranging the work so that doing it well is the easy thing to do.

---

## Find problems while they are small

A spelling mistake costs nothing while you are writing the invitation. It costs a little on the proof. It costs a lot once two hundred copies are in the post.

```steps cols=4
In conversation | A few minutes to put right | green
While making it | Hours, while you still remember | blue
In the final checks | Weeks, and other work has to wait | amber
In people's hands | Refunds, repairs and lost trust | red
```
[[CAPTION:Figure]] The later you find a problem, the more it can disturb.

You may hear that a mistake costs ten times more at each stage. Be careful with that rule. A study of 171 software projects found no steady rise in the effort needed to fix problems found later (Menzies et al., 2017). Those projects all worked in one careful way, and the study counted only software effort.

The rule is safest where fixing means undoing something physical, repeating an official test, or visiting a customer. Work out the cost for your own work instead of borrowing a number.

Final checks still matter. But their best use is to teach you something. Each time one finds a problem, ask how you could have found it a stage earlier.

---

## Make the work easy to check

Some things are easy to check and some are not. A clear glass jar tells you when the rice is running out. A tin does not. You can design for this, and there are three things to aim for.

1. **Easy to test.** You can try one part without needing all the others. If the only way to test the brakes is to drive the finished car, you have left it too late.
2. **Easy to see.** When something goes wrong, it says so, and it says what. A smoke alarm is better than a smell.
3. **Hard to spread.** One failure stays where it started. A house has several fuses, so that a faulty kettle does not turn off the freezer.

Each of these is cheap to include at the start and expensive to add later. Ask about them while the shape of the work is still being decided (Chapter 13).

---

## Three habits that keep quality up

Good design gives you the chance. Daily habits do the rest.

### Join things up early and often

Two halves of a bridge can each be perfect and still not meet. Put the parts together as soon as you have something to join, even if it is rough. Then do it again every week or two.

Whatever you need for that, such as a test room or a set of samples, order it at the start. People often treat it as a luxury, and then the whole job waits for it.

### Have somebody else look

You cannot proofread your own letter well, because you see what you meant to write. Ask another person to look at anything that matters.

Keep each piece small. A person can read two pages with care, and will only skim fifty. Use a tool for the mechanical checks, such as spelling and sums. Then the reader can think about whether the thing makes sense.

For work that is costly to undo, have the people it affects look before you commit. A mistake on a drawing takes minutes to correct. The same mistake in metal takes weeks.

### Decide about every problem within two days

A long list of known problems teaches everybody to ignore problems. When you find one, choose within two days.

```mermaid
flowchart LR
    P["A problem<br>is found"] --> Q{"What will<br>we do?"}
    Q -->|"It hurts people,<br>or blocks the work"| F["Fix it now"]
    Q -->|"It can wait"| D["Write it down with<br>a date and an owner"]
    Q -->|"It is not worth it"| C["Say so,<br>and close it"]

    style P fill:#F1EFE8,stroke:#5F5E5A,color:#2C2C2A
    style Q fill:#FAEEDA,stroke:#854F0B,color:#633806
    style F fill:#FCEBEB,stroke:#A32D2D,color:#791F1F
    style D fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style C fill:#E1F5EE,stroke:#0F6E56,color:#085041
```
[[CAPTION:Figure]] Three honest answers. "Leave it on the list" is not one of them.

"We will not fix this" is a perfectly good answer when it is true. It is much better than a list of five hundred things that nobody has read.

The Guidelines give engineering teams the detail, for [testing](../../guidelines/testing-principles-and-strategy.md), [review](../../guidelines/pull-requests-and-review.md) and [defects](../../guidelines/defects-and-technical-debt.md).

---

## Ask two questions, all the way through

You can follow a recipe perfectly and serve a dish that nobody likes. So there are two questions, and you need both.

```compare
| Did we make it right? | Did we make the right thing?
Compares it with | What was agreed | What people really need
Who can answer | The people who made it | The people who use it
How to find out | Check it and measure it | Watch someone use it
Usual name | Verification | Validation
```
[[CAPTION:Figure]] Two different questions. A perfect answer to the first tells you nothing about the second.

Most teams ask the first question often and the second one once, at the end. Ask the second early. Walk through a normal day with someone who will use the thing. Show them a rough version. Let them try it on a cold morning, when they are in a hurry.

---

## Let the proof collect itself

Some work has to be proved to somebody else, such as an auditor, an insurer or a safety regulator. Many teams do the work first, and then spend months assembling a file to show that they did it. They end up writing down reasons that they no longer quite remember.

A hospital nurse writes on the chart at the bedside, at the time. Do the same. If you record decisions as you make them, link each test to what it proves, and keep your risk list current, most of the file already exists.

Appendix D shows how this fits particular standards.

---

## Watch three numbers

Counting problems does not tell you much. A team that looks hard will find more than a team that does not. These three are harder to fool.

| Measure | What it tells you |
| :--- | :--- |
| **What got through** | How many problems were found by the next stage, or by a customer, instead of by you |
| **How long it hid** | The time between making a mistake and finding it |
| **How much you redo** | The share of your time that goes on work you thought was finished |

[[CAPTION:Table]] Three measures of quality. Look at the direction, not the exact number.

Never use them to rank people. As soon as you do, people will stop reporting (Chapter 21).

---

## An engineering example

This example is invented.

A company makes a bedside pump for hospitals. Every release ends with six weeks of testing, and every time the testers find about forty faults. The company's first idea is to hire more testers.

Instead, the team looks at where last year's faults began. Most came from one place: the join between the pump and its display. The two halves met for the first time in the final test.

So they build a simple stand-in for each half. Now the pump team can test against a pretend display every day, and the display team can do the opposite. They also invite two nurses to try each new screen while it is still a drawing.

At the next release the testers find nine faults, and the final phase takes two weeks. Nobody was told to try harder. The mistakes simply had nowhere to hide.

---

## Try it on your own work

1. Take your last serious problem. When was it made, and when was it found?
2. Who knew about it before you did? What stopped them saying so, or stopped you hearing?
3. Which part of your work can only be tested at the very end? What would let you test it sooner?
4. How long is your list of known problems? When did somebody last read all of it?
5. When did you last watch somebody use what you make?

Quality needs time and clear limits. Chapter 12 covered the time. Chapter 16 covers the limits, and who decides.
