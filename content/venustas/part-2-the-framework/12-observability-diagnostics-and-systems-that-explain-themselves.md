---
title: "Chapter 12: Systems That Explain Themselves"
---

# Chapter 12: Systems That Explain Themselves

The washing machine stops halfway through, with the clothes still in the water. An engineer comes out on Thursday, presses the button, and it runs perfectly. *"Can't find anything wrong with it."* On Saturday it stops again.

Everyone involved has been let down. The owner has wet clothes and a bill. The engineer has wasted a journey. The maker has a customer who will buy something else next time. And nobody has learned anything, because the one thing that knew what had happened, the machine, said nothing.

Things go wrong in every product, service and organisation. The good ones can tell you what happened. This is not luck, and it cannot be added in a hurry on the bad day. It has to be designed in.

---

## Four habits of a system that explains itself

```mermaid
flowchart LR
    B["Before<br>Count the small signs"] --> D["During<br>Keep the fault small"]
    D --> N["Right now<br>Tell the person<br>in front of it"]
    N --> A["Afterwards<br>Remember the<br>last moments"]
    A -->|"What we learned"| B
    style B fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style D fill:#FAEEDA,stroke:#854F0B,color:#633806
    style N fill:#EEEDFE,stroke:#534AB7,color:#3C3489
    style A fill:#E1F5EE,stroke:#0F6E56,color:#085041
```
[[CAPTION:Figure]] Four habits, one for each stage of a fault.

### 1. Remember the last moments

Aircraft carry flight recorders because, after an accident, memory is unreliable and evidence is lost. The recorder does not prevent anything on that flight. It makes the next one safer.

Few things need a flight recorder, but most would benefit from the idea. When something fails, keep a short record made at the time: what was happening, what had just changed, and what the conditions were. Five facts written down at once are worth more than an hour of guessing next week.

Make the record automatic if you can. People in the middle of a problem are busy with the problem.

### 2. Count the small signs

Big failures usually send messages ahead. The door sticks a little more each week. Calls about the same form creep up. One supplier is late, then late again.

Any one of these is easy to shrug off, and that is why you should count them. A count turns *"it seems worse lately"* into *"four last month, eleven this month"*, and lets you act on an ordinary Tuesday and not at midnight.

Choose a few things to count, and look at them regularly. Recording everything feels thorough, but it buries the signs you need.

### 3. Keep the fault small

A large ship is divided into compartments, with watertight doors between them. A hole floods one compartment, and the ship stays afloat.

Ask of each part: *if this stops, what else stops with it?* Then ask whether it needs to. A shop whose card reader is down should still be able to sell for cash. A team should be able to work when one person is ill. When the outside world is the problem, wait a while before trying again. A hundred people redialling the same engaged number only keep it engaged.

A small fault is also easier to understand, because there are fewer places to look.

### 4. Tell the person in front of it

The person who finds the fault is seldom an expert. What they need is a plain answer to three questions: *Is it working? If not, which part? What should I do now?*

```compare
| Leaves them guessing | Helps them act
A machine | Error 0x4F | Water is not draining. Clean the filter behind the front panel
A website | Something went wrong | Your card was declined. You have not been charged
A colleague | It's broken again | Orders after 2 pm are not reaching the warehouse
```
[[CAPTION:Figure]] The same three faults, reported badly and well.

---

## People are part of the system

A system cannot explain itself if people are afraid to. If the first question after a problem is *"Whose fault was it?"*, the small signs stop being reported, and the first anyone hears is the crash.

Ask *"What happened, and what made it easy to happen?"* instead. Thank the person who reports their own mistake. They have given you what the silent washing machine could not.

---

## An engineering example

A monitoring unit beside a railway keeps restarting. Without a record, it is taken down, sent back, tested on a warm desk and found to be fine. It goes back out, and restarts again.

Now suppose that the unit keeps a tiny note each time it stops. The note reads: *stopped while waiting for the radio, after four seconds, battery voltage low, minus 18 degrees.* An engineer who reads that does not need the unit on a desk. The radio draws the most power, cold weakens the battery, and the two together starve the rest of the unit. The next step is to test that one idea in the cold.

The note takes less space than this paragraph. It has to be planned before the unit is built.

---

## Where to start on Monday

1. Take the last problem that ended with "we never found out why".
2. Ask which five facts, recorded at the time, would have answered it.
3. Arrange for those five to be recorded from now on, automatically if possible.
4. Rewrite the one error message or status report that causes the most confusion.

Chapter 13 applies the same standard to words: a document should also explain itself to a stranger.

For crash records, health counters and status lights in devices, see the [logging, debug and diagnostics guideline](../../guidelines/logging-debug-and-diagnostics.md).
