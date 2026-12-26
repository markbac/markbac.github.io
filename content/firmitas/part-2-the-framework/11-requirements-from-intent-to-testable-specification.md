---
title: "Chapter 11: Requirements: From Intent to Testable Specification"
---

# Chapter 11: Requirements: From Intent to Testable Specification

"Just a trim, please," says the customer. The hairdresser cuts off two inches. The customer had meant half an inch.

Both of them know what a trim is. They never compared notes. And with a haircut, as with most work, it is hard to put back what you have taken off.

A **requirement** is something that somebody needs, written down so that you can check whether they got it. This chapter is about writing it so that two people picture the same thing.

---

## Find out what it is for

Most requests reach you second-hand. Somebody asked for something, somebody else wrote it down, and it arrived as a list. *Utilitas* [Chapter 2](../../utilitas/part-1-why-capable-programmes-build-the-wrong-thing/02-the-customer-is-not-the-business.md) shows how much gets lost on the way, and [Chapter 7](../../utilitas/part-2-the-framework/07-requirements-as-testable-value-hypotheses.md) has five checks to make before you agree to anything.

Do two things before you start.

- **Go and see.** Let the people who will make it watch the work that it is for.
- **Ask about an ordinary Tuesday, a year from now.** Who will run it, clean it, mend it and update it? Invite those people. They will ask for things that nobody else thinks of.

---

## Words that hide a decision

Some words sound like an answer, and are really a question that nobody has asked.

| What it says | What has not been decided |
| :----------------------- | :------------------------------------------ |
| "Suitable lighting" | Suitable for reading, or for finding the door? |
| "As required" | Required by whom? How often? |
| "Fast" | One second, or one day? |
| "Easy to use" | By whom, after how much practice? |
| "Etc." | What else? |

[[CAPTION:Table]] Five phrases to search for in any document.

If you leave the word in, the decision still gets made. Somebody makes it alone, on a busy afternoon, and does not know that it was a decision. You find out at the end.

So search for these words, and replace each one. If nobody knows the answer yet, write down who will find out, and by when.

---

## Seven questions for each request

```compare
| "The hall needs suitable heating" | "The hall is at 18 °C by 9 a.m. when it is 0 °C outside"
Can it be read in only one way? | No | Yes
Can we test it? | No | Yes, with a thermometer
Does it ask for one thing? | Yes | Yes
```
[[CAPTION:Figure]] The second one is longer by a few words, and saves an argument in January.

Those are the first three questions. Here are the other four.

4. **Where did it come from?** If you want to change it, you need to know who will mind.
5. **Where does it stop?** Say what is not included. "The hall, and not the kitchen or the toilets."
6. **Is it a need, or somebody's idea for an answer?** "Warm by nine" is a need. "Four electric heaters" is an answer, and there may be a better one.
7. **Do both sides agree?** The person who needs it should say, "Yes, that would solve it." The person who makes it should say, "Yes, I can do that, and I know how to check."

Do not forget **how well** it has to work. "It takes card payments" is only half of a request. How quickly? How safely? What happens when the signal goes? Engineers call these **non-functional requirements**. They are the ones that are most often left out, and they are very hard to add at the end.

---

## Match the care to the cost of being wrong

You do not need seven questions to buy biscuits.

| If a mistake is... | For example | How much to write |
| :------------------- | :--------------------------- | :----------------------------------- |
| Cheap, and quick to undo | The wording on a web page | A sentence, and a chat |
| Costly, and slow to undo | A printed catalogue | Each request, with a way to check it |
| Dangerous, or against the law | A medicine label | All of that, plus who agreed and what proves it |

[[CAPTION:Table]] Write as much as a mistake would cost you.

---

## Break big needs into small ones

"Get everybody out safely if there is a fire" is a good need, and nobody can go and build it. Split it until each piece can be checked.

```mermaid
flowchart TD
    A["Everybody gets out<br>safely in a fire"] --> B["The alarm is heard<br>in every room"]
    A --> C["The building is<br>empty in 3 minutes"]
    C --> D["Every door opens<br>without a key"]
    C --> E["The exit lights work<br>in a power cut"]

    style A fill:#EEEDFE,stroke:#534AB7,color:#3C3489
    style B fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style C fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style D fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style E fill:#E1F5EE,stroke:#0F6E56,color:#085041
```
[[CAPTION:Figure]] The green boxes are small enough to give to somebody, and to test.

Engineers call this a **requirement breakdown structure**, or RBS. The Guidelines have an [engineering example with four levels](../../guidelines/requirements-and-traceability.md#worked-example-four-levels-of-requirement).

Keep the lines between the boxes. They answer two useful questions.

- **Going up: why are we doing this?** Somebody wants to save money on the exit lights. The line shows them what the lights are for.
- **Going down: what else will change?** The rule becomes two minutes, and not three. The line shows which doors and lights to look at again.

Without those lines, only one person can answer. They are usually on holiday.

---

## An engineering example

This example is invented.

A firm makes alarms for shop freezers. The request says, "The alarm shall warn staff promptly if the temperature is too high."

The software engineer takes "promptly" to mean ten seconds. The tester takes it to mean five minutes, because a freezer warms up a little whenever somebody opens the door. The shop's manager, when they ask her, says that she does not care about the door. She wants to know before the food spoils.

So they write, "If the freezer stays above minus 15 °C for 20 minutes, the alarm sounds, and the manager gets a text within one minute." They add, "Defrosting is not included. The freezer reports that itself."

It took a phone call and half an hour. The first version would have woken her three times a night, and she would have pulled out the plug.

---

## Try it on your own work

1. Search a current document for "suitable", "appropriate", "as required" and "etc." How many did you find?
2. Give one request to two people, and ask each to describe the result. Do they match?
3. Choose three requests. How would you prove that each one had been met?
4. Which of your requests is really somebody's idea for an answer?
5. If one of them changed tomorrow, who would know what else to alter?

Clear requests save time only if people have the time to think. That is Chapter 12.
