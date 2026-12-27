---
title: Threat modelling foundations
---

# Threat modelling foundations

Before a long car journey, you might ask what could spoil it. A flat tyre is likely enough to carry a spare. A meteor is not worth planning for. Threat modelling is the same conversation about a system: what could go wrong, how much would it matter, and what will we do about it?

It is cheapest to have the conversation early. A weak idea on a whiteboard takes a minute to change. The same idea in 400 boxes on posts could take months.

## Four questions

Most methods come down to four questions. You can answer them with a whiteboard, the right people and an hour or two.

```mermaid
flowchart LR
    A["What are we<br/>building?"] --> B["What could<br/>go wrong?"]
    B --> C["What will we<br/>do about it?"]
    C --> D["Did we do<br/>a good job?"]
    D -->|"Something changed"| A
```

[[CAPTION:Figure]] The four questions go round again whenever the system changes.

Invite someone who builds it, someone who runs it and someone who knows how customers use it. They will each see different problems.

## 1. What are we building?

Draw the parts, and the information that moves between them. Then mark each place where something you trust meets something you don't. This is called a **trust boundary**, and it's where most of the interesting problems are.

```mermaid
flowchart TB
    subgraph Park["In the park: anyone can reach it"]
        direction LR
        Port["Service socket"]
        subgraph Box["Watering controller"]
            Chip["Main chip"]
            Memory["Memory chip"]
        end
        Valve["Water valve"]
    end
    subgraph Service["Web service: staff only"]
        direction LR
        Gate["Device gateway"]
        Data["Readings and settings"]
    end
    Port --> Chip
    Chip <--> Memory
    Chip --> Valve
    Park <-->|"Mobile network"| Service
    Gate <--> Data
```

[[CAPTION:Figure]] The watering controller, with a box around each area of trust.

The drawing already raises questions. Who can use the service socket? Could someone read the memory chip? Should the valve obey any message that arrives?

Keep the drawing simple. If it doesn't fit on one page, draw one page for the whole system and another for each risky part.

## 2. What could go wrong?

Take each part and each arrow in turn. **STRIDE** is a list of six kinds of problem, and it helps you to think beyond the obvious ones. The name comes from their first letters.

| Kind of problem | In plain words | In the park |
| --- | --- | --- |
| **Spoofing** | Pretending to be someone else | A laptop pretends to be a controller and sends false readings |
| **Tampering** | Changing something you shouldn't | Someone swaps the software on the memory chip |
| **Repudiation** | Denying that you did it | Nobody can tell who opened the valve at 3 am |
| **Information disclosure** | Seeing something private | A stolen box gives up its password |
| **Denial of service** | Stopping it from working | A flood of messages leaves the service too busy to answer |
| **Elevation of privilege** | Doing more than you're allowed to | A gardener's account can change every park in the city |

[[CAPTION:Table]] The six kinds of problem in STRIDE.

Write each one as a short story: who does what, and what happens next. "Tampering risk on flash" is hard to discuss. "Someone copies the memory chip and learns the password that every box shares" is easy.

Don't stop at attackers. Mistakes and breakdowns cause plenty of harm too, such as a wrong setting sent to all 400 boxes at once.

### Look at one goal in depth

For the worst outcomes, start from what the attacker wants and work backwards. The result is called an **attack tree**.

```mermaid
flowchart TD
    Goal["Open valves in every park"] --> A["Take over the web service"]
    Goal --> B["Pretend to be the service"]
    Goal --> C["Send a bad software update"]
    A --> A1["Steal a staff password"]
    B --> B1["Device does not check who it is talking to"]
    C --> C1["Steal the key that signs updates"]
    C --> C2["Device accepts unsigned updates"]
```

[[CAPTION:Figure]] An attack tree for one goal. Each branch at the bottom is something you can block.

Nobody has to touch a box to do any of these. For this goal, a stronger case on the box would not help, but a second sign-in step for staff would.

## 3. What will we do about it?

You will have more problems than time, so put them in order. For each one, agree two things: how bad it would be, and how likely it is. High, medium and low are usually enough.

| Problem | How bad | How likely | Decision |
| --- | --- | --- | --- |
| Every box shares one password, and someone reads it from a stolen box | High | High | Fix before launch: give each box its own key |
| Someone sends a bad update to every box | High | Low | Fix before launch: sign updates |
| Someone breaks open one box and turns on one valve | Low | High | Accept it, and send an alert if water runs too long |
| Someone reads soil moisture figures | Low | Medium | Little extra work, because the connection is protected anyway |

[[CAPTION:Table]] Part of the park's list, with the most serious problems first.

You have four choices for each problem:

- **Reduce it** by adding a defence.
- **Avoid it** by leaving out the risky feature.
- **Pass it on**, for example by using a payment company instead of storing card numbers.
- **Accept it**, and write down who agreed and why.

You may also meet **DREAD**, which gives each threat a score from 1 to 10 on five points. Microsoft, where it began, has since dropped it, because two people often give the same threat very different scores. A number can look more certain than it is.

## 4. Did we do a good job?

Check that every important problem has a decision, an owner and a test. "Updates are signed" is a claim. Sending an unsigned update and watching the box refuse it is evidence.

Then keep the model alive. Look at it again when:

- you add a new way in, such as a phone app or a service socket
- you start to hold a new kind of information
- a weakness is found in a part you use
- the product goes somewhere new, such as from a park to a factory

## Common mistakes

- **Doing it once.** A model from three years ago describes a product you no longer sell.
- **Leaving it to a specialist.** They know the attacks, but the team knows the system.
- **Listing everything.** Ten problems that get fixed are better than a hundred in a file.
- **Starting with the answer.** "We need encryption" is not a threat. Ask what it protects, and from whom.

## Try it

Pick one arrow on your own drawing, ideally one that crosses a trust boundary. Go through the six kinds of problem and write one short story for each. It should take about 15 minutes.
