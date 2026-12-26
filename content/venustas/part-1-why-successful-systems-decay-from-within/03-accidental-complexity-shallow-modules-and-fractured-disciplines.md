---
title: "Chapter 3: Accidental Complexity, Shallow Modules, and Fractured Disciplines"
---

# Chapter 3: Accidental Complexity, Shallow Modules, and Fractured Disciplines

Working out how much tax a person owes is hard. Lives are complicated, and the rules have to be fair to all of them. Finding the right form on the website, and typing the same address into it four times, is also hard. But that part is somebody's fault.

The first kind of difficulty belongs to the problem. It is called **essential complexity**, and you cannot remove it without giving up on the problem. The second kind we made ourselves. It is called **accidental complexity**, and it can go.

When something old becomes slow and frightening to change, the second kind is nearly always to blame. This chapter covers three ways that it gets in.

---

## 1. Parts that make you do the work

A good coffee machine has one button. Behind it, the machine heats the water, measures the coffee and watches the pressure. A bad one makes you do all three, in the right order, and blames you when the coffee is cold.

You can judge any part of anything in the same way. **How much does it do for you, and how much does it ask you to know?**

```compare
| Shallow | Deep
What you see | Eighteen buttons | Three buttons
What it does for you | Very little | A great deal
What you need to know | How it works inside | What you want
Everyday example | A form that asks for the same thing four times | A light switch
```
[[CAPTION:Figure]] A shallow part and a deep one.

This matters because people can hold only a few things in mind at once. One well-known review puts the number at about four (Cowan, 2001). A deep part uses up one of the four. A shallow part uses them all, and then you make mistakes, however clever you are.

### When a secret gets out

Every part should keep some things to itself. If your plumber stores the spare key under the third flowerpot, that is fine. If the window cleaner, the neighbours and the milkman all depend on it being there, you can never move the pot.

The same happens inside a product or an organisation. One team knows that the price list is always in column G. Soon six other spreadsheets rely on it. Then somebody adds a column, and seven things break at once.

The parts looked separate on the diagram. They were tied together by a secret that had leaked. Chapter 6 is about keeping secrets in.

---

## 2. Gaps that belong to nobody

Three firms work on the same street in one summer. In May the water company digs up the pavement, mends its pipe and puts everything back neatly. In June the gas company digs up the same stretch. In July the broadband company does it again.

Each of them did its own job well. Nobody's job was the *street*.

Large pieces of work go wrong in this way all the time. Chapter 14 explains why: the way that people are divided up tends to show in what they make. Wherever two groups meet, there is a gap, and the hardest problems fall into it.

```mermaid
flowchart LR
    A["Team one<br>does its part well"] --> G1(["Whose job<br>is this?"])
    G1 --> B["Team two<br>works round it"]
    B --> G2(["And this?"])
    G2 --> C["Team three<br>works round that"]
    C --> D["The customer<br>gets all of it"]

    style A fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style B fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style C fill:#EEEDFE,stroke:#534AB7,color:#3C3489
    style G1 fill:#FCEBEB,stroke:#A32D2D,color:#791F1F
    style G2 fill:#FCEBEB,stroke:#A32D2D,color:#791F1F
    style D fill:#F1EFE8,stroke:#5F5E5A,color:#2C2C2A
```
[[CAPTION:Figure]] The boxes are looked after. The gaps between them are not.

It is worst when each group finishes before the next one starts. By the time the second group sees the problem, the first has moved on, and the only choice left is to work round it. That workaround becomes a puzzle for the third group.

The cure is to bring people together before anything is fixed, and to give somebody the job of looking at the whole. Chapter 7 covers this.

---

## 3. Being ready for things that never happen

Neglect is not the only cause. Trying too hard does just as much harm.

Somebody has been hurt by a mess before, and vows that it will never happen again. So they plan for everything. The new shed gets foundations for a second storey. The form for borrowing a projector has a section for international loans. The system for three simple tasks can, in theory, do three hundred.

There are two problems with this. Everybody has to walk through all that extra machinery to get to the part they need. And the guess about the future is usually wrong. When the real change arrives, it is one that nobody thought of. Now you have the machinery *and* a workaround.

So the target is in the middle.

```segments
title: How much structure?
33 | Too little | Everything is tied to everything, and every change is a risk | red
34 | Enough | Each part hides something real, and earns its place today | green
33 | Too much | Layers for a future that never comes | red
```
[[CAPTION:Figure]] Both ends are complicated. Simple is in the middle, and it takes work to stay there.

A useful test for any layer, form or rule is to ask, "**What would go wrong today if this were not here?**" If the honest answer is "nothing, but one day it might", take it out. You can add it when the day comes.

---

## An engineering example

This example is invented.

A team makes a small weather station. To read the temperature, any other part of the software has to do four things in order. It must wake the sensor, wait a moment, read a number, and correct it for the type of sensor. The instructions are in a comment.

There are eleven places that do this. Two of them forget to wait. One uses the correction for last year's sensor. The readings are nearly right, and that is worse than being wrong, because nobody notices for months.

The team changes it so that there is one request: *what is the temperature, in degrees?* The waking, the waiting and the correction all happen behind it. Eleven places become simpler on the same day. When the sensor changes the next year, the team edits one file.

An enthusiastic engineer suggests going further, with a general system for any sensor that might ever be invented. The team says no, kindly. It has one sensor.

---

## Try it on your own work

1. Take something that annoys you every week. Does the difficulty belong to the problem, or did somebody make it?
2. Which part of your work makes people do four steps when they only want one thing?
3. What would break if you moved a column, a folder or a key? Who depends on it without telling you?
4. Where do two teams meet? Who looks after the gap?
5. What have you built for a future that has not arrived? Could you take it out?

These are faults in the things we make. Chapter 4 looks at the places where we make them.
