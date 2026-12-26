---
title: "Chapter 6: Conceptual Integrity and Deep Modules"
---

# Chapter 6: Conceptual Integrity and Deep Modules

Think of two restaurants. In the first, you order "the fish". In the second, you must tell the kitchen which pan to use, how hot to make the oven, and when to turn the fish over.

The second one gives you more control. Nobody would call it better. And if it bought a new oven, every customer would have to learn a new order.

Anything that people use has an outside and an inside: a form, a department, a machine, a piece of software. This chapter is about getting the line between them right. It is probably the most useful skill in this book.

---

## A good part keeps secrets

```iceberg waterline="The fish, please"
above: What you want
above: What it costs
above: When it is ready
below: Which supplier
below: Which pan and oven
below: Who is cooking tonight
below: What happens if it burns
```
[[CAPTION:Figure]] A good part. Everything below the line can change without the customer noticing.

John Ousterhout calls this a **deep** part. It does a great deal, and it asks you to know very little. A **shallow** one makes you do most of the work yourself.

The first restaurant shows what a deep part gives you:

- **The inside can change.** A new oven or a new supplier needs no new menu.
- **The words belong to the user.** The menu says "fish", and not the name of the supplier's grade.
- **Problems arrive in a form you can act on.** "The fish is off tonight" is useful. "Burner three has failed" is not.

To design one, start with the secrets and not with the steps. The idea comes from David Parnas, and it takes three questions.

```steps cols=3
What is likely to change? | A supplier, a price, a rule, the order of the steps | blue
Who will keep that secret? | One part, and only one. If two know it, both must change | blue
What do others need to say? | As little as possible, in words that will still make sense in ten years | green
```
[[CAPTION:Figure]] Three questions to ask before you draw any lines.

The guideline on [interfaces and co-design](../../guidelines/interfaces-and-co-design.md#worked-example-a-narrow-software-interface) has an engineering version, with code.

---

## Take the trouble yourself

Sooner or later, something awkward turns up. The address is abroad. The payment arrives twice. It is tempting to pass it on: add a box to the form, and let the user sort it out.

Do not. **You make the thing once. A thousand people use it.** If you deal with the awkward case, it is dealt with. If you pass it on, a thousand people have to understand it, and some will get it wrong.

Three checks help:

1. **Can I remove a question?** A tax form that already knows your address should not ask for it.
2. **Does the outside give away the inside?** "Error 40: table locked" tells a customer about your computer. "Please try again in a minute" tells them what to do.
3. **Can somebody use it wrongly by accident?** Do not put up a sign. Change the shape. A diesel nozzle is too wide to go into most petrol cars, so nobody needs to read the warning.

---

## One style for the whole

Good parts are not enough. They also have to feel as if they belong together (Chapter 2).

That is lost in two opposite ways. In the first, every team invents its own habits, and whoever comes next has to learn six of them. In the second, a distant committee sends down rules that nobody on the ground had a say in.

The answer sits between the two. **The people who look after the design are people who work on it.** *Firmitas* [Chapter 16](../../firmitas/part-2-the-framework/16-governance-guardrails-and-decision-authority.md) explains how to set up reviews that way. Three habits matter most:

- **Keep the shared rules few.** Five to eight pages is plenty. Cover the things that everyone must do the same way, and let a tool check them where it can.
- **Review the real thing.** Look at the actual drawing, form or code together, and not at slides about it.
- **Help to simplify it.** When a join turns out to be awkward, sit down with the people doing the work and make it smaller.

---

## Try it on your own work

1. Pick something that other people use and you look after. What do they have to know about the inside?
2. If you changed how it works tomorrow, who would notice? Should they?
3. Which step could you take off the user and do yourself, once?
4. Can someone use it in the wrong order? Could you make that impossible?
5. Which five things should everyone on your team do the same way?

Chapter 7 takes the same idea to the joins between teams: how to shape together what must work together.
