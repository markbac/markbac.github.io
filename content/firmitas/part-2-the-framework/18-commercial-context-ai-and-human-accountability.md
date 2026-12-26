---
title: "Chapter 18: Commercial Context, AI, and Human Accountability"
---

# Chapter 18: Commercial Context, AI, and Human Accountability

A new assistant starts on Monday. They are astonishingly quick. They never complain, and they write beautifully. They also never ask what you meant. If your instructions leave something out, they make it up, and they sound certain about it.

You would find them very useful. You would not let them send anything out unread.

That is a fair description of AI at work. This chapter is about it, and about the other thing that presses on a good team from outside: the business around it. Both come down to one idea. **You can pass on the work, but somebody still has to answer for it.**

---

## The business around the work

A team can do everything in this book and still get stuck, because the organisation around it has started twice as much as its people can carry.

You cannot fix that from inside one project. But you can insist on two things:

- **Before we start, what will wait?** Something always does. Ask for its name.
- **If we go wrong, who else is hurt?** If another promise depends on yours, put that on the risk list, with a date.

*Utilitas* [Chapter 15](../../utilitas/part-2-the-framework/15-portfolio-flow-capital-allocation-and-kill-criteria.md) covers the rest: how many things to run at once, which to do first, and when to stop one.

It works the other way, too. Every choice that the team makes has a cost that lasts for years. If people never see that cost, some will spend too much on perfection and others will save in the wrong place. Show them the whole of it. *Utilitas* [Chapter 9](../../utilitas/part-2-the-framework/09-physical-digital-lifecycle-total-cost-of-ownership.md) explains how to add it up.

---

## AI is a supplier

AI tools can draft a letter, a plan, a report or a piece of software in seconds. That is a real gain. But drafting was rarely the hard part.

```compare
| Before | With AI
Saying clearly what you want | Some of the effort | Much more of it
Writing the draft | Most of the effort | Hardly any
Checking that it is right | What was left over | Much more of it
Answering for it | You | Still you
```
[[CAPTION:Figure]] The work does not disappear. It moves to each end.

So treat AI as **a fast outside supplier that takes everything literally**. Give it a clear brief, and you get a useful draft. Give it a vague one, and it fills the gaps with confident guesses. Either way, you would never let a supplier approve its own work.

```mermaid
flowchart LR
    SPEC["A person says<br>what is wanted"]
    AI["AI writes<br>a draft"]
    QA["A person<br>checks it"]
    ACC["A named person<br>signs for it"]

    SPEC -->|"A clear brief"| AI
    AI -->|"Not trusted yet"| QA
    QA -->|"It holds up"| ACC
    QA -.->|"Something is wrong"| SPEC

    style SPEC fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style AI fill:#FFF4CC,stroke:#B38F00,color:#4D3B00
    style QA fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style ACC fill:#EEEDFE,stroke:#534AB7,color:#3C3489
```
[[CAPTION:Figure]] AI writes the draft. People ask for it, check it and sign for it.

---

## Four rules

1. **Write a clearer brief.** A person who meets a vague instruction stops and asks. An AI tool usually guesses.
2. **Check it independently.** Neat work looks correct. Do not let the tool's own checks be the only proof of the tool's own work.
3. **Record where you used it** when safety or the law is involved.
4. **Name the person who answers for it.** A tool cannot explain a decision to an inspector, or come out at midnight.

The [AI Engineering Playbook](../../ai-playbook/index.md) is the full guide for all three books. It has the detailed rules, a checklist to copy, and how strict to be for different kinds of work.

---

## What does not change

Four of the twelve principles matter more with AI, and not less.

| Principle | What it means here |
| :----------------------------------- | :------------------------------------------ |
| **3. People own their promises** | A tool can suggest a date. Only a person can promise it |
| **4. Those closest to the work know most** | They can tell whether a tidy answer would survive in the real world |
| **6. Decisions are worth recording** | Accepting a draft is a decision. Somebody made it, for a reason |
| **12. People are your best investment** | If juniors never learn to do it, nobody will be able to check it |

[[CAPTION:Table]] Old principles, and a new tool.

The last row is the quiet one. It is tempting to let AI do the simple work that beginners used to do. But that is how beginners became experts. If you remove the first step of the ladder, in ten years there will be nobody at the top who can tell a good answer from a confident one.

---

## An engineering example

This example is invented.

A team asks an AI tool to write the software that controls a pump. It takes four minutes, and it is neatly written. The tool writes the tests as well, and they all pass.

An engineer reads it before it goes any further. The software stops the pump when the tank is full. The brief did not say what to do if the level sensor stops working. The tool assumed that a sensor always works, and so did its tests.

The engineer adds one sentence to the brief, and the second draft is right. The team saved most of a week. They would have lost far more than that in the first flooded basement.

---

## Try it on your own work

1. What waits because of the project that you are on? Does the person who is waiting know?
2. Which of your choices this year will somebody still be paying for in five?
3. Where do you use AI? Who checks the result, and against what?
4. Whose name is on it?
5. What are your newest colleagues no longer getting the chance to learn?

This is the end of Part Two. Part Three is about making these habits last.
