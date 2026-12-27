---
date: 2025-02-18T09:24:00
authors:
  - markbac
categories:
  - Engineering practice
slug: why-some-companies-struggle
---

# Why Some Companies Struggle with Software Development

Some companies have money, time and clever people, and still struggle to deliver software. They're not short of advice either. Fred Brooks wrote _The Mythical Man-Month_ in 1975, and most of what he warned about still happens every day.

<!-- more -->

The usual story is that the people are the problem. I don't think so. Most of the time, good people are working inside habits that make good work hard. The hopeful part is that habits can be changed.

```mermaid
flowchart LR
    A[Hurry to hit the date] --> B[Cut corners]
    B --> C[Every change gets slower]
    C --> D[Experienced people leave]
    D --> E[Lessons are forgotten]
    E --> A
```

## "We're different"

Every struggling project looks familiar from the outside: a date nobody believes, a design nobody had time to think about, and warnings that nobody passed on. From the inside, it feels unique. "That won't happen here" is a comfortable thought, and it stops people from learning from everybody else.

**What helps:** before a big project starts, ask what went wrong on the last three like it, here or elsewhere. Then ask what will be different this time. "Better people" isn't an answer.

## Decisions are made far from the work

The person choosing the date, the tool or the supplier often isn't the person who'll live with it. That's not foolishness. They've been asked for an answer, and nobody has shown them what it will cost.

It also happens when software is run like a building project, with a fixed plan and a fixed price. A building's design is mostly settled before work starts. With software, you learn what you need partly by making it.

**What helps:**

- Bring experienced engineers into the decision, not only into the delivery.
- Give estimates as a range, and update them as you learn.
- When a late project needs rescuing, cut what it has to do before you add people. Brooks's point still holds: new people need teaching, and the people who teach them are the ones doing the work.

## Short-term wins, long-term costs

Moving fast feels good at the start. Then each new feature breaks something else, releases become frightening, and nobody is quite sure how it all fits together. "We'll fix it later" is a promise with no date on it.

Some shortcuts are sensible. The trouble is the ones that nobody wrote down.

**What helps:**

- Ask what a shortcut will cost in a year's time, and who will pay.
- Write it down as a debt, with a date to look at it again.
- Put the basics in early: automated tests, small releases, and somebody else reading each change.

## Rituals without the reasons

A team can have daily stand-ups, two-week sprints and a wall of coloured cards, and still work exactly as it did before. Agile doesn't mean "no plan", and it doesn't mean "no documents". When a team is judged on how many points it finishes, it will finish a lot of points.

**What helps:** for each meeting and report, ask what would go wrong without it. If nobody can say, stop it for a month and see.

## The wrong things get rewarded

People tend to do what they're rewarded for. In many places, launching something big gets noticed, and keeping something running quietly doesn't. New features find a budget more easily than repairs do.

**What helps:** measure what happens after the launch as well. Is it reliable? Is it cheap to change? Do people still want it a year later? Then thank the people who made that true.

## Bad news travels slowly

If the person who raises a problem gets the blame for it, problems stop being raised. Projects are renamed instead of reviewed, and the same mistake is made again by a new team.

**What helps:** review what went wrong without looking for somebody to blame. Write down what you'd do differently, in a page that the next team will really read. Leaders can go first, by saying what _they_ got wrong.

## Good people leave

Good engineers want to build good things. They'll try to fix what's broken. If they're heard, things improve. If they aren't, they go, and they take what they know with them.

**What helps:** when somebody good leaves, find out why, and tell the people who can change it. Better still, ask the ones who haven't left yet.

## Where to start

You don't need a transformation programme. Pick the one problem your team complains about most, and change one habit:

| If you hear this… | Try this first |
| --- | --- |
| "We never hit our dates" | Give a range, and show what changed since the last one |
| "Every release is scary" | Release something small every week |
| "Nobody knows how this works" | Have two people work on it, then write one page |
| "We said this would happen" | Review one past project, without blame |
| "Nobody listens to the engineers" | Put one in the room before the next big decision |

Look again after a month. If it helped, keep it and pick the next one.

*Three older posts on the same subject are now combined in this one.*

## Further reading

- Fred Brooks, _The Mythical Man-Month_ (1975)
- Tom DeMarco and Tim Lister, _Peopleware_ (1987)
- Gene Kim, Kevin Behr and George Spafford, _The Phoenix Project_ (2013)
