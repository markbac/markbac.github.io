---
title: "Chapter 2: Entropy, Drift, and the Loss of Conceptual Integrity"
---

# Chapter 2: Entropy, Drift, and the Loss of Conceptual Integrity

Every kitchen has a drawer that started tidy. One day someone was in a hurry and put the tape measure in with the spoons. Nothing went wrong. A year later, nobody can find anything, and no single person made it so.

Things that people use and change get messier, unless somebody works to keep them tidy. Meir Lehman studied large software systems and wrote this down as a law more than forty years ago. It holds for drawers, forms, timetables and rule books too.

This chapter is about how it happens, and why it is so hard to notice.

---

## Small steps, large slope

There are two ways to do a job.

```compare
| Get it done | Get it done, and leave it clear
You ask | What is the quickest way to make this work? | What would this look like if we had always meant to do it?
Today | Finished by lunch | Finished by mid-afternoon
In two years | Nobody dares to touch it | It is still easy to change
```
[[CAPTION:Figure]] John Ousterhout calls the first way tactical, and the second way strategic.

The first way is not laziness. On any single day it is the sensible choice. That is the trap: the cost of each step is too small to see.

Suppose that each quick fix makes the next job half a per cent slower. You would never notice that. But they build on each other.

```chart type=line title="How long the same job takes, if each quick fix adds half a per cent" ylabel="Times as long" unit="" height=300
Start | 1
50 fixes | 1.28
100 fixes | 1.65
150 fixes | 2.11
200 fixes | 2.71
```
[[CAPTION:Figure]] The same job, measured against the first time. This is a sum and not a measurement, but many teams will know the feeling.

After two hundred fixes, everything takes nearly three times as long. Nobody can point to the fix that did it.

The remedy is cheap if you do it all the time. Give about a tenth of each job to leaving things clearer than you found them. It feels slow in the first week. Within a year you are ahead.

---

## One mind, or many

Imagine a cookery book written by twelve people who never met. One uses grams, another uses cups. One lists the ingredients first, and another mentions them as they come up. One says "a hot oven", and leaves it there. Every recipe works. The book is still exhausting to use.

Now imagine one with a single style. Once you have cooked from two pages, you know how to read all the rest.

Frederick Brooks called this **conceptual integrity**: the whole thing feels as if one mind had designed it. When you have learned one part, you can guess the others. When it is lost, people have to learn every part from the beginning, and they make mistakes at each change of style.

It does not need a dictator. A few agreed rules are enough, if the people who do the work look after them together. Chapter 6 shows how.

---

## When every customer is special

The fastest way to lose your way is to be popular.

A school runs one trip a year, and has one permission form for it. The trip is popular, so there are soon more. The swimming trip needs a line about medicines, so somebody copies the form and adds one. The trip to France needs a line about passports. Two years later there are twenty-five forms in the folder, each with its own name and its own instructions. New staff take a month to learn them.

Then somebody looks at the folder properly.

```mermaid
flowchart LR
    Z["What is in the folder<br>25 special<br>forms"] -->|"Look for what<br>really differs"| B["Where to?"]
    Z --> F["How long?"]
    Z --> S["What risks?"]
    B --> O["One simple<br>form"]
    F --> O
    S --> O

    style Z fill:#FCEBEB,stroke:#A32D2D,color:#791F1F
    style B fill:#EEEDFE,stroke:#534AB7,color:#3C3489
    style F fill:#EEEDFE,stroke:#534AB7,color:#3C3489
    style S fill:#EEEDFE,stroke:#534AB7,color:#3C3489
    style O fill:#E1F5EE,stroke:#0F6E56,color:#085041
```
[[CAPTION:Figure]] Twenty-five special cases turn out to be three questions.

There were never twenty-five forms. There were three questions. The school can now plan a trip that nobody has thought of yet, and new staff learn the job in a day.

Most collections of special cases hide something like this. It is hard to see from the inside, because the cases arrive one at a time and each has a customer's name on it. Chapter 9 is about finding it.

---

## An engineering example

SignalCore, from Chapter 1, went the same way. By Year 4 the software had twenty-nine exceptions, many of them named after a customer or a country.

Underneath, only two things differed. One was a handful of numbers, such as when to turn the heater on. The other was which version of the circuit board was inside. A few settings would have covered every customer so far, and the next one too.

The team could have found that in Year 2, when there was one exception. By Year 4 it needed months.

---

## Try it on your own work

1. Which "just this once" from last year is still there?
2. What takes longer now than it did two years ago? Can anybody say why?
3. Find two documents or forms that do similar jobs. Do they look as if the same people made them?
4. List your special cases. What are the two or three ways in which they really differ?
