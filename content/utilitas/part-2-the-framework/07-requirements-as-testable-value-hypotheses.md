---
title: "Chapter 7: Requirements as Testable Value Hypotheses"
---

# Chapter 7: Requirements as Testable Value Hypotheses

A man goes into a hardware shop and asks for a ladder. "What's it for?" asks the owner. He wants to get a ball off the roof of his shed. The owner lends him a broom.

The owner lost a sale that day, and has had a loyal customer ever since.

People rarely ask for what they need. They ask for the first answer that they thought of. If you simply write it down, you may do an excellent job of making the wrong thing.

*Firmitas* [Chapter 11](../../firmitas/part-2-the-framework/11-requirements-from-intent-to-testable-specification.md) shows how to write a request clearly. This chapter comes just before that. **Is it the right request, and how could you find out cheaply?**

---

## Turn the request into a guess

A request sounds certain. "We need a touchscreen in every clinic." Underneath, there is always a guess: "If we do this, that will get better."

Say the guess aloud, and you can test it. We call it a **value hypothesis**. It takes four questions.

```steps cols=4
What is wrong now? | Who has the problem, and how often? | blue
What would change? | From what, to what? What is that worth in a year? | blue
What else could work? | List the answers, from the simplest upwards | amber
How could we be wrong? | Find a test that takes a week or two | green
```
[[CAPTION:Figure]] Four questions that turn a request into something that you can test.

Try it on the touchscreens. This example is invented. Suppose that the clinic in Chapter 6 is one of 200, and that each screen costs £3,000. So this is a request for £600,000.

1. **What is wrong now?** At nine in the morning, patients queue for about twelve minutes, just to say that they have arrived. Some miss their appointment while they are standing in the building.
2. **What would change?** The queue would take less than two minutes. Each reception desk would save about an hour a day, and fewer people would miss their turn.
3. **What else could work?** Patients already get a text to remind them. It could have a link in it that says "I'm here". That would cost about £20,000, once, for all 200 clinics.
4. **How could we be wrong?** Try the link in two clinics, for a week.

```compare
| A touchscreen in every clinic | A link in the text message
Cost | £600,000 | £20,000
Who cleans and mends it? | Somebody, in 200 places | Nobody
Patients without a phone | Can use the screen | Go to the desk, which is now quiet
How to find out | Buy the screens | Try it for a week
```
[[CAPTION:Figure]] The same problem, and two answers to it.

The screen may still turn out to be better. The point is that you can now find out, for the price of a week.

If the request had said "touchscreens" from the first day, everybody would have done their job well. The screens would have passed every test. And nobody would ever have asked.

---

## Find the gaps before you sign

Chapter 2 showed how two people can read one sentence in two ways. The buyer pictures more, and the seller pictures less. We call it the **ambiguity gap**.

You cannot close it by writing five hundred pages. Go through these five questions together, before anybody signs. Suppose that you are supplying a coffee machine to an office.

| Ask about | For example |
| :--------------------------- | :---------------------------------------------- |
| **1. Where it joins on** | Who connects the water? Does it take the staff cards that we already have? |
| **2. Where it will live** | Is there room for it? How hot does the kitchen get? |
| **3. What happens when something fails** | If the card system is down, can people still have coffee? |
| **4. Who looks after it** | Who fills it, cleans it and mends it? How soon do they come? |
| **5. How long it must last** | For how many years will there be parts? What will that cost? |

[[CAPTION:Table]] Five checks. The arguments in year two nearly always come from one of these.

For each one, write down **what is included and what is not**. The second list feels unfriendly. It is the kinder of the two, because it is the one that prevents the surprise.

### Offer a menu, and not a refusal

"That's not included" starts an argument. A price starts a conversation.

> *The machine takes coins and bank cards. If you would like it to take your staff cards as well, that is £900 more, and two weeks longer.*

Now the customer can choose, and it is their money. They may say yes. They may find that they did not want it so very much.

Appendix C has a form for the five checks, with an engineering example.

---

## Not everything is a "must"

Ask people to mark what they must have, and they will mark nearly all of it. It costs them nothing.

So put two numbers beside each item: roughly **what it is worth**, and roughly **what it will cost over its whole life**. Rough is good enough. You only need to know which corner it belongs in.

| | Costs little | Costs a lot |
| :------------------- | :------------------------------- | :------------------------------- |
| **Worth a lot** | Do it first, and protect it | Look for a simpler way, or agree a price |
| **Worth a little** | Leave it for later | Say no, whoever is asking |

[[CAPTION:Table]] Four corners, and what to do in each.

The bottom right corner needs some courage. The things in it often belong to somebody important.

---

## An engineering example

This example is invented.

A chain of shops asks for a camera inside every one of its 400 freezers. The price is £240,000, and £30,000 a year to run.

The supplier asks what is wrong now. Staff leave the doors open. About once a month, a freezer full of food is thrown away, and that costs roughly £1,500. So the most that the cameras could save is about £18,000 a year. They would cost more to run than they could ever save.

What else could work? A switch on the door costs £6. It sounds a buzzer if the door stays open for a minute.

They fit switches in five shops for a month. In that time, not one door is left open. Fitting all 400 freezers costs £9,000, and nobody mentions cameras again.

---

## Try it on your own work

1. Take the last thing that you were asked for. What problem was it meant to solve?
2. What is the simplest answer that might work? Why was it not suggested?
3. What could you try in one week that might show you that you are wrong?
4. Choose something that you have agreed to supply. Which of the five checks have you not discussed?
5. What is in your bottom right corner? Who put it there?

To put a price on each corner, you need to be comfortable with money that comes and goes over several years. Chapter 8 shows how.
