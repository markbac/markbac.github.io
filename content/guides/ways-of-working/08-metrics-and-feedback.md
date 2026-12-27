---
title: Metrics and feedback
---

# Metrics and feedback

Suppose that you want to get fitter, so you weigh yourself every morning. The number goes up, and you feel bad. It goes down, and you feel good. But the scales can't tell you whether you can climb the stairs without stopping, and that was why you started.

Numbers about work have the same trouble. They're useful when they help you to ask a better question. They do harm when they become the aim.

## Start with a question

Don't begin with what's easy to count. Begin with something that you want to know.

| Question | Something to look at | Take care |
| --- | --- | --- |
| How long do people wait for a change? | Days from "yes, let's do it" to people using it | One slow job can hide in an average |
| Do we break things? | How many releases had to be corrected | Fewer releases also makes this fall |
| How quickly do we recover? | Hours from "it's broken" to "it's working" | Count from when it broke, not from when you noticed |
| Are we doing too much at once? | Jobs started and not finished | Waiting jobs count as well |
| Is it helping? | Complaints, calls, and people who use it | Ask them too |
| Can we keep this up? | Ask the team, every couple of weeks | Only works if it's safe to answer |

[[CAPTION:Table]] Six questions that are worth asking. Three or four numbers are plenty.

The last two are the easiest to leave out, because they're harder to count. They matter most.

## Look at the change, not the number

The park team takes nine days to finish a job. Is that good? Nobody can say. It depends on the job, the team and the week.

But suppose that it was five days in spring, and has crept up ever since. Now there's something to talk about:

```mermaid
xychart-beta
    title "Days to finish a job, on average"
    x-axis ["Apr", "May", "Jun", "Jul", "Aug", "Sep"]
    y-axis "Days" 0 --> 10
    bar [5, 5, 6, 7, 8, 9]
```

[[CAPTION:Figure]] One month tells you nothing. Six months tell you a story.

The chart doesn't say why. The team talks, and finds that every job now waits for one person to check it. They agree that two more people can check. Next month, they'll see whether it helped.

That is all that a number is for. It starts the talk, and then it tells you whether your idea worked.

## How numbers go wrong

When a number becomes a target, people meet the target. They don't do it out of dishonesty. They do what they're asked.

- Ask for more jobs finished, and the jobs get smaller.
- Ask for fewer faults reported, and people stop reporting them.
- Ask for more tests, and you get tests that check nothing.

So use numbers in pairs that pull against each other. Look at speed *and* at how often you had to correct something. If one gets better and the other gets worse, you haven't improved. You've moved the problem.

## Never measure a person

Don't count what each person produces, and never put names in a table.

It's unfair, because the person who spent a week helping others appears to have done nothing. It also stops people from helping, and from telling you the truth. Once that happens, all of your other numbers are wrong too.

If you're worried about how someone is getting on, talk to them.

## Listen as well

Some of the best signs aren't numbers. The same question comes up three times in a week. The tester sighs when a certain part is mentioned. A council says "it's fine" in a voice that means it isn't.

Ask the people who use your product what annoys them. Ask the newest person in the team what puzzled them. Write it down next to the numbers.

## Do something about it

Every two or three weeks, sit down together for an hour. It's often called a **retrospective**.

1. What went well?
1. What got in the way?
1. What one thing shall we try?
1. How will we know whether it helped?

```mermaid
flowchart LR
    A["Notice<br/>something"] --> B["Talk about<br/>the cause"]
    B --> C["Try one<br/>change"]
    C --> D["Look again"]
    D -->|"It helped"| E["Keep it"]
    D -->|"It didn't"| B
```

[[CAPTION:Figure]] Treat each change as a trial. It's all right if it doesn't work.

Begin each time with the last thing that you tried. If nothing ever comes of these talks, people will stop saying what they think, and you can't blame them.

Look for what let the mistake happen, not for who made it. "Anyone could have pressed that button" leads to a better button.

## Before you move on

- [ ] Each number answers a question that we really have.
- [ ] We look at a few numbers, over months.
- [ ] Every number about speed has one about quality beside it.
- [ ] No number is about a single person.
- [ ] We ask people, as well as counting.
- [ ] We can name the last thing that we changed, and say whether it helped.
