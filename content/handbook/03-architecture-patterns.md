---
title: Architecture patterns
---

# Architecture patterns

People have been solving the same few problems for a long time. How do you divide a large thing into parts? How do the parts talk to each other? What happens when one of them breaks? A pattern is an answer that has worked before, with its good and bad sides already known.

No pattern is best. Each one makes some things easy and others hard, so the question is always **"which problem do we have?"**

| If your problem is… | Look at |
| :--- | :--- |
| We are just starting | A modular monolith |
| We can't test the rules without the hardware | Hexagonal architecture |
| Our teams keep waiting for each other to release | Microservices |
| Many parts need to know when something happens | Events |
| It must work when the internet is down | Processing at the edge |

[[CAPTION:Table]] Start from the problem.

## One program, well organised

A **monolith** is one program that does everything. The word has become an insult, which is unfair. One program is simple to build, test and run, and its parts can call each other instantly.

The trouble comes when everything inside it is tied to everything else. Then a small change to the invoices breaks the alarms.

A **modular monolith** keeps the single program, but puts firm walls inside it. Each module has its own data, and the others may only ask for things through its front door.

```mermaid
flowchart TD
    IN["Requests come in"] --> D
    IN --> R
    subgraph APP["One program"]
        D["Devices<br>owns the device list"]
        R["Readings<br>owns the history"]
        W["Warnings<br>owns the rules"]
        D <-->|"asks"| R
        R -->|"tells"| W
    end
```
[[CAPTION:Figure]] One program with walls inside it.

**For most new products, start here.** If a module later needs a life of its own, the wall is already where you need to cut.

## Keep the rules away from the machinery

The heart of the greenhouse alarm is a rule: warn the gardener when it is close to freezing. That rule has nothing to do with databases, radio or phones. If it is mixed up with them, you can't test it without all of them.

**Hexagonal architecture**, described by Alistair Cockburn and also called ports and adapters, puts the rules in the middle. Around them are **ports**, which say what the rules need ("something that can send a message"). Outside are **adapters**, which do it in a particular way ("send it by text").

```mermaid
flowchart LR
    S["Sensor adapter"] --> P1["Port:<br>a new reading"]
    T["Test adapter"] --> P1
    P1 --> C["The rules<br>'Warn below 2 °C'"]
    C --> P2["Port:<br>send a message"]
    P2 --> X["Text adapter"]
    P2 --> E["Email adapter"]
```
[[CAPTION:Figure]] Tests plug in exactly where the real sensor does.

The more traditional choice is **layers**: screens on top, rules in the middle, database at the bottom. It is easy to understand. Its weak point is that the rules often end up depending on the database. See [architecture principles](../standards/software-architecture-principles.md) and the [primer on hexagonal architecture](../primers/hexagonal-architecture.md).

## Many small services

With **microservices**, each part is a separate program with its own data, and its own team can release it without asking anyone.

| | One program | Many services |
| :--- | :--- | :--- |
| **Releasing** | Everything together | Each on its own |
| **Data** | Can be shared safely | Each service keeps its own |
| **When a part fails** | It can take the rest down | The others can carry on, if you planned for it |
| **Talking to each other** | Instant and reliable | Over a network, which can be slow or fail |
| **Running it** | Simple | Needs good monitoring, automation and skills |

[[CAPTION:Table]] What you gain, and what you pay.

They are worth it when several teams keep getting in each other's way, or when one part needs far more computing power than the others. They are not worth it for three people and one product. You would have swapped a problem in the code for a problem on the network, where it is harder to see.

**Watch for the worst of both:** services that must all be released together. That is still one program, but now with a network in the middle. The [primer on this choice](../primers/modular-monolith-vs-microservices.md) goes further.

## Tell everyone who needs to know

In most systems, one part calls another and waits for the answer. With **events**, a part announces that something has happened, and anyone who is interested reacts.

```mermaid
sequenceDiagram
    participant S as Sensor
    participant B as Message broker
    participant H as History
    participant W as Warnings
    participant G as Gardener

    S->>B: "Greenhouse is 1.8 °C"
    B-->>H: Copy
    B-->>W: Copy
    H->>H: Save it
    W->>W: Is it too cold? Yes
    W->>G: "Your greenhouse is close to freezing"
```
[[CAPTION:Figure]] The sensor does not know who is listening.

This makes it easy to add things. A weekly report can start listening tomorrow, and the sensor never changes. The price is that it becomes harder to follow what happens, because no single place shows the whole story.

You will meet three related terms:

- **Choreography and orchestration.** In choreography, each service reacts to events by itself. In orchestration, one coordinator tells the others what to do. Orchestration is easier to follow when the steps must happen in order.
- **Event sourcing.** You store every change, and not only the latest state, as a bank statement does. It gives a full history, and is more work to build.
- **CQRS.** You use one model for changing data and another for reading it. It helps when the two needs are very different, and is a nuisance when they aren't.

### Queues and topics

A **message broker** sits between the parts and passes messages on. It does this in two ways.

```mermaid
flowchart LR
    P["Sender"] --> Q[("Queue")]
    Q --> C1["Worker 1"]
    Q -. "or" .-> C2["Worker 2"]
    U["Publisher"] --> T{{"Topic"}}
    T --> S1["Subscriber A"]
    T --> S2["Subscriber B"]
```
[[CAPTION:Figure]] A queue gives each message to one worker. A topic gives everyone a copy.

- **Use a queue for a job** that must be done once, such as "send this invoice".
- **Use a topic for news**, such as "a new reading has arrived".

Whichever you use:

- **Expect repeats.** Most brokers promise to deliver at least once, so the same message can arrive twice. Handling it twice must do no harm. This is called being [idempotent](../primers/idempotency.md).
- **Say "done" after the work, not before.** Otherwise, a crash in between loses the message.
- **Put bad messages aside.** If one always fails, move it to a separate queue after a few tries, so that it doesn't block the rest.
- **Name topics with care.** A pattern such as `site/device-type/device/reading` makes it easy to choose what to listen to, and who may.
- **Lock the door.** Every sender and listener should prove who it is, and use only the topics that it needs.
- **Watch the backlog.** A growing queue is an early sign of trouble.

## Work that happens near the device

The broadband fails on the coldest night of the year. If every decision is made in the cloud, the tomatoes are lost.

**Edge computing** means doing some of the work close to the device, here in the gateway. A sensible split is:

| Near the device | In the cloud |
| :--- | :--- |
| Anything that must work without the internet | Anything that needs data from many homes |
| Quick reactions | Long histories and reports |
| Private data that need not leave the house | Managing and updating all the devices |

[[CAPTION:Table]] What to do where.

When the connection drops, the gateway **stores and forwards**. It keeps the readings, still sounds a local alarm, and sends the rest later. When thousands of gateways come back at once, each should wait a random moment before it sends. Otherwise, they will knock the service over just as it recovers. See the [primer on edge computing](../primers/edge-computing-for-iot.md).

### Keep devices in their own part of the network

A cheap smart plug should not be able to reach the computer that holds your accounts. Put things that need different amounts of trust in separate zones, with rules about who may talk to whom.

```mermaid
flowchart TD
    I["Internet"] <--> R["Router with a firewall"]
    R <--> T["Trusted<br>Laptops and phones"]
    R <--> S["Servers<br>Storage and home hub"]
    R <--> D["Devices<br>Sensors, plugs, cameras"]
    R <--> N["New or unknown<br>Internet only, or nothing"]
    D -->|"Readings only"| S
```
[[CAPTION:Figure]] Devices may pass readings to the hub, and little else.

The same idea works at every size, from a home to a factory. New devices start in the least trusted zone, and move when somebody has checked them.

## Mixing patterns

Real systems use several. The greenhouse alarm might have hexagonal code inside the gateway, a modular monolith in the cloud, and events between the two. That is fine, as long as you can say what problem each one solves.

## In short

- Start from the problem and not from the pattern.
- One well-organised program is a good first choice.
- Decide early what must keep working when the network doesn't.

[Chapter 4](04-api-design-and-management.md) looks at how the parts talk to each other.
