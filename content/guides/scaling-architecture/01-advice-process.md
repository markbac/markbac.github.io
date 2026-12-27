---
title: The advice process
---

# The advice process

The advice process is one rule with one condition.

> **The rule:** anybody can make an architectural decision.
>
> **The condition:** before deciding, they must ask two groups of people: everybody who will be seriously affected, and people who know the subject well.

That's all of it. The rest of this page is about doing it well.

```mermaid
flowchart LR
    A["You need<br/>a decision"] --> B["Write down<br/>the problem and<br/>the options"]
    B --> C["Ask those<br/>it affects"]
    B --> D["Ask those<br/>who know"]
    C --> E["Decide"]
    D --> E
    E --> F["Record it,<br/>with the advice"]
```

[[CAPTION:Figure]] The advice process from start to finish.

## Advice isn't agreement

You have to ask, and you have to listen. You don't have to agree.

This is what makes it quick. A group that needs everybody to agree will talk until the most stubborn person wins, or choose something that nobody minds and nobody likes. Here, one person or one team decides, and they own the result.

If you go against somebody's advice, write down what they said and why you chose differently. It's fair to them, and it's useful later if they were right.

## Who to ask

Start with the people who would be annoyed to find out afterwards.

| If you're changing | Ask those it affects | Ask those who know |
| --- | --- | --- |
| An interface that others call | The teams that call it, and outside partners | Somebody who has changed an interface before |
| Where the data is stored | Whoever runs it at night, and whoever pays for it | Somebody who knows that kind of database |
| The processor in a device | Firmware, production test and hardware | Somebody who has moved between processors |
| How people sign in | Every team with a sign-in, and the support desk | A security specialist |
| What you store about people | The teams that use the data | The person responsible for data protection |

[[CAPTION:Table]] Who to ask, for some common decisions.

You don't need a meeting for each one. A message, a comment or ten minutes at a desk is often enough.

## Look for people who disagree

It's tempting to ask the people who'll say yes. You'll learn more from the others.

It's easier than it sounds, because you don't have to win. You only have to understand. Try asking:

- "What have I missed?"
- "If you wanted to break this, how would you do it?"
- "What would make this annoying for your team?"

When somebody's objection is written down and answered, they often start to help.

## Big decisions want to become smaller

If your idea affects twenty teams, you have twenty teams to talk to. That's a lot of work, and it's meant to be. It makes you ask whether the decision could be smaller.

```mermaid
flowchart LR
    A["One decision<br/>that affects<br/>twenty teams"] --> B{"Can it be<br/>split?"}
    B -->|"yes"| C["Several decisions<br/>that affect<br/>three teams each"]
    B -->|"no"| D["Ask all twenty.<br/>It's that important"]
```

[[CAPTION:Figure]] The cost of asking pushes decisions towards the right size.

Smaller decisions are quicker, and easier to undo. The systems they shape tend to be easier to change too.

## Where it goes wrong

- **People ask too late.** If the code is written, you're not asking for advice. Ask while you'd still change your mind.
- **People ask and don't listen.** It shows, and next time nobody will bother to answer.
- **The old boss still decides.** If a senior person overrules one decision, everybody goes back to waiting. That person has to give advice like anybody else.
- **Nobody writes it down.** Then the same discussion comes round again.

## Try it

Pick one decision that you'd normally send for approval, where a mistake could be undone. Write half a page, ask four people, and decide. Then ask them how it felt.

The next chapter covers the [four things that keep teams in step](02-alignment-mechanisms.md).
