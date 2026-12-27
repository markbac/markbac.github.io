---
title: How C4 works
---

# How C4 works

Ask three people to draw the system they work on. You'll get three different pictures. One has servers, one has classes, and one has a cloud with an arrow going into it. None of them is wrong, but you can't put them side by side.

Usually it's for one of these reasons:

- **The boxes mean different things.** Is this one a program, a machine or a team?
- **The arrows don't say anything.** Is it a message, a function call, or just "these two are related"?
- **Everything is at once.** The customer, the database and a source file are on the same page.

C4 fixes these three things, and not much more. That's why people keep using it.

## Zooming in

Think of a map on your phone. You don't look for a street on a map of Europe. You start with the country, and zoom in until you see what you need.

| Level | What it shows | Who it's for |
| --- | --- | --- |
| **1. Context** | Your system as one box, with the people and systems around it | Everybody |
| **2. Containers** | The parts of your system that run or store something | Anybody technical |
| **3. Components** | The main pieces inside one container | People who work on that part |
| **4. Code** | Classes and functions | Almost nobody. Your editor can draw it when you need it |

[[CAPTION:Table]] What each level is for.

You don't have to draw all four. Draw a level when somebody needs it.

## The four words

C4 gives four words a fixed meaning.

- **Person:** somebody who uses the system.
- **Software system:** something that's useful to people as a whole. It's either yours or somebody else's.
- **Container:** something that runs or stores data by itself. A phone app, a web service, a database or the firmware in a device.
- **Component:** a group of related code inside a container, with a clear job.

"Container" is the one that confuses people. It has nothing to do with Docker. A good test is: could it stop working while the rest carries on? If so, it's probably a container.

## The rule about arrows

Every arrow says two things: what happens, and how.

```mermaid
flowchart LR
    A1["Sensor"] --- A2["Cloud"]
    B1["Sensor"] -->|"Sends readings<br/>[MQTT over TLS]"| B2["Cloud"]
```

[[CAPTION:Figure]] The first pair tells you that something is going on. The second tells you what.

If you can't write the label, you've found something that you don't know yet. This is one of the best reasons to draw the diagram.

Point the arrow the way that the action goes. "Reads settings from" points at the thing being read.

## Using it for devices

C4 was made for software, and some things in a device aren't software. Here's one way to handle them:

| In your product | In the diagram |
| --- | --- |
| The firmware image | A container |
| A flash chip that holds settings | A container that stores data |
| A sensor chip | Something outside the firmware that it reads from |
| A task or a driver in the firmware | A component |
| A bus, such as I2C or SPI | The "how" on an arrow |
| The circuit board, the battery and the enclosure | Part of the [deployment diagram](07-deployment-and-dynamics.md) |

[[CAPTION:Table]] Where the parts of a device go.

These are choices, not rules. Make yours, write them next to the diagram, and use them everywhere.

## It doesn't care how you draw

C4 doesn't tell you which colours, shapes or tools to use. A whiteboard is fine. Add a key if you use colours, and a title that says what the diagram shows.

If a diagram needs to last, write it as text and keep it with the code. The [next chapter](02-diagrams-as-code-tooling.md) is about that.

## Further reading

- Simon Brown, [c4model.com](https://c4model.com/). The original description, with examples.
