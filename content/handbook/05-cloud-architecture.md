---
title: Cloud architecture
---

# Cloud architecture

If you need a van once a month, you hire one. If you deliver parcels every day, you probably buy one. If you only want a sofa moved, you pay somebody and never see the van.

The cloud offers the same choices for computers. You can rent the machine, rent a place that runs your program, or pay for each small job. This chapter is about choosing, and about keeping what you rent under control. The example is the cloud service behind the invented greenhouse alarm.

## How much do you want to look after?

| What you rent | They look after | You look after | Good for |
| :--- | :--- | :--- | :--- |
| **A machine** (IaaS) | The building, the hardware and the network | Everything on it, including security updates | Unusual needs, or software that must be moved as it is |
| **A place for containers** (CaaS) | The machines, and most of the system that runs the containers | Your containers and how they are set up | Many services, and a team that knows how |
| **A place for a program** (PaaS) | All of that, plus the operating system | Your program and your data | Most ordinary web services |
| **Single functions** (serverless) | Almost everything | Small pieces of code | Work that comes and goes |
| **A finished product** (SaaS) | Everything but your data and settings | Who may use it, and what you put in it | Email, accounts, and anything that isn't special to you |

[[CAPTION:Table]] From renting a machine to renting the result.

**Start as far down the table as you can**, and move up only when something forces you to. Every row up gives you more control, and more to do at three in the morning.

Your data and who can reach them stay your responsibility in every row. The provider locks its building. It can't lock a door that you left open.

## One cloud, or several?

People often suggest using two providers, in case one fails. It sounds prudent. It also means two sets of skills, two sets of bills, and software that can use only what both have in common.

```mermaid
flowchart TD
    Q1{"Does the law or a customer<br>say where data must stay?"}
    Q1 -->|"Yes"| A["Use a provider with a site there,<br>or keep that part yourself"]
    Q1 -->|"No"| Q2{"Must you survive the loss<br>of a whole provider?"}
    Q2 -->|"Yes, and we will<br>pay and practise for it"| B["Use two providers"]
    Q2 -->|"No"| C["Use one provider,<br>in two locations"]
```
[[CAPTION:Figure]] Most products need the box at the bottom right.

For most products, **one provider in two separate locations** covers the likely failures at a fraction of the cost.

You can still avoid being trapped. Package your programs in standard containers. Prefer databases that several providers offer, such as PostgreSQL. Keep a tested way to get your data out. The last one matters most.

## Serverless

With serverless, your code sleeps until something happens. A reading arrives, a function wakes, does one job, and goes back to sleep. You pay only while it works.

```mermaid
flowchart LR
    T["Something happens<br>A reading arrives"] --> F["A function wakes<br>and does one job"]
    F --> D[("Database")]
    F --> M["Message to<br>the gardener"]
    F -.-> Z["Back to sleep"]
```
[[CAPTION:Figure]] No work, no cost.

It suits work that comes in bursts. Three things catch people out:

- **Waking up takes time.** This is called a cold start. It can be a fraction of a second or several seconds, depending on the language and the size of the program. A nightly report won't notice, but a person waiting for a screen will.
- **The same event can arrive twice.** Record what you have already handled, so that the gardener doesn't get two messages.
- **It can grow faster than the things behind it.** A thousand functions can wake at once and ask one database a thousand questions. Put a limit on it, or a queue in between.

If the work is steady all day, a program that is always on is often cheaper. See the [primer on serverless](../primers/serverless-computing.md).

## Streams of events

A few hundred sensors are easy. If a million of them report every minute, you need something built for it.

A **streaming platform**, such as Apache Kafka, works like a diary. New events are written at the end, and nothing is crossed out. Each reader keeps its own bookmark.

```mermaid
flowchart LR
    P["Gateways"] --> L0["Part 0<br>sensors A to M"]
    P --> L1["Part 1<br>sensors N to Z"]
    subgraph LOG["The diary (a topic)"]
        L0
        L1
    end
    L0 --> H["History<br>has read up to today"]
    L1 --> H
    L0 --> W["Warnings<br>has read up to today"]
    L1 --> W
    L0 --> R["New report<br>is reading last month"]
    L1 --> R
```
[[CAPTION:Figure]] Each reader goes at its own speed.

- **Order is kept only within a part** (called a partition). Put all of one sensor's readings in the same part, and they stay in order.
- **Readers don't disturb each other.** A new one can start from last month and catch up.
- **More parts let more workers share the load.** Choose the number with some care, because changing it later can disturb the order.

It is a powerful tool that needs looking after. If an ordinary queue will do, use one. See the [primer on Kafka](../primers/kafka-event-streaming.md).

### A standard envelope

When many systems share events, it helps if each one has the same outside, whatever is inside. **CloudEvents** is an open standard for that.

```json
{
  "specversion": "1.0",
  "type": "com.example.greenhouse.too-cold",
  "source": "/homes/042/greenhouse",
  "id": "e84d2b45-1234-5678-9abc-def012345678",
  "time": "2026-11-20T02:14:00Z",
  "datacontenttype": "application/json",
  "data": { "temperature_c": 1.8, "limit_c": 2.0 }
}
```

The outside says what, where and when. The details are inside.

## Write down how it is built

Somebody sets up a server by clicking through forty screens. It works. A year later it breaks, they have left, and nobody knows which forty screens.

**Infrastructure as code** means writing the set-up in files, and letting a tool build it. The files are kept, reviewed and tested like any other code.

```mermaid
flowchart LR
    E["Change the file"] --> P["The tool shows<br>what would change"]
    P --> R["Another person<br>reviews it"]
    R --> A["The tool<br>makes the change"]
    A --> C["It checks that<br>nothing has drifted"]
    C -.->|"Something was<br>changed by hand"| E
```
[[CAPTION:Figure]] Nobody changes the real system by hand.

Three habits make it work:

1. **Say what you want, and not how to get there.** Tools such as Terraform, OpenTofu and Bicep compare what you want with what exists, and work out the steps.
2. **Replace and don't repair.** Build a new copy with the update, move the work across, and delete the old one. If it goes wrong, the old one is still there.
3. **Look for drift.** Somebody will fix something by hand in an emergency. Have the tool notice, so that the fix gets into the files.

**GitOps** goes one step further. A program watches the files, and keeps the real system matching them. See the [primer on infrastructure as code](../primers/infrastructure-as-code.md).

## Watch the bill

Cloud bills surprise people because nothing stops you from spending. Set a budget with a warning on the first day. Label everything with the team that owns it. Switch off test systems at night. Decide how long you keep data, because storage grows quietly for ever.

## In short

- Rent the most finished thing that meets the need.
- Two locations are usually enough. Two providers usually aren't worth it.
- If it isn't written down, you can't build it again.

[Chapter 6](06-iot-and-embedded-systems.md) goes to the other end of the wire: the device in the greenhouse.
