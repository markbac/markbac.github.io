---
title: Software development practices
---

# Software development practices

A good kitchen isn't tidy because the chef likes tidying. It is tidy because at eight o'clock on Saturday, with forty orders waiting, nobody has time to look for a clean pan.

Good habits in software do the same job. They feel slow on a quiet day, and they are what saves you on a bad one. This chapter covers the few that matter most.

## Keep the code simple

| The idea | In plain words | When it goes too far |
| :--- | :--- | :--- |
| **Keep it simple** | The plainest thing that works | It works only for the easy cases |
| **You aren't going to need it** | Don't build for a future that may not come | You ignore a need that you know is coming |
| **Don't repeat yourself** | Keep each rule in one place | You join two things that only looked alike |
| **SOLID** | Five habits for parts that are easy to change and test | Ten small files to add two numbers |

[[CAPTION:Table]] Four ideas, and how each one can be overdone.

The third column is there because every good rule has a point where it starts to hurt. The [architecture principles](../standards/software-architecture-principles.md) have the detail.

## Choose a rhythm

| Way of working | How it goes | Suits |
| :--- | :--- | :--- |
| **Scrum** | Plan one to four weeks, do it, show it, improve | A team building a product, with work that can be planned a little ahead |
| **Kanban** | Take the next job when you finish one, and limit how many are open | Support, and work that arrives without warning |
| **A mix** | Regular reviews, with a limit on open jobs | Teams with some of each |

[[CAPTION:Table]] Three ways to organise the work.

The name matters less than three habits: finish things before you start more, show the result often, and change what isn't working. See the [primer on Scrum and Kanban](../primers/scrum-vs-kanban.md).

### Ready and done

Two short lists prevent many arguments.

```mermaid
flowchart LR
    A["An idea"] -->|"Is it ready?"| B["Being built"]
    B --> C["Checked by<br>someone else"]
    C -->|"Is it done?"| D["Released"]
```
[[CAPTION:Figure]] One question before you start, and one before you finish.

- **[Ready](../templates/definition-of-ready.md)** means that we know what is wanted, how we will test it, and what it depends on.
- **[Done](../templates/definition-of-done.md)** means that it is tested, reviewed and documented, and could be released today. "Done, apart from the tests" isn't done.

## Small changes, checked by someone

Three habits work together:

- **Merge often.** Keep a branch for days and not for months. Two people who work apart for a long time will not enjoy the reunion. See the [Git guide](../guides/git/index.md).
- **Say what you did and why.** A message such as `fix: warn at 2 °C, not 20 °C` helps the next person. It can also produce the release notes for you. See [commits and versions](../guidelines/version-control-and-versioning.md).
- **Have another person read it.** Keep each change small enough to read properly. People find problems in a small change. In a huge one, they say "looks good". See [pull requests and review](../guidelines/pull-requests-and-review.md).

If an AI tool helped to write the change, the same rules apply, and you still answer for it. The [AI Engineering Playbook](../ai-playbook/index.md) explains how.

## Write it down where people will find it

Documents that live far from the code go out of date, because nobody remembers them. **Documentation as code** means keeping them beside the code, as plain text, and changing both together. The same tools can check the spelling and the links, and publish the result. This site is made that way. See [documentation as code](../guidelines/documentation-as-code.md).

### Four kinds of document

A frequent mistake is to write one document for everybody. **Diátaxis**, by Daniele Procida, separates four needs.

| Kind | The reader says | For the greenhouse alarm |
| :--- | :--- | :--- |
| **Tutorial** | "Teach me" | Your first sensor in 30 minutes |
| **How-to guide** | "Help me do this" | How to replace a battery |
| **Reference** | "Tell me exactly" | Every setting and its limits |
| **Explanation** | "Help me understand" | Why the alarm works without the internet |

[[CAPTION:Table]] Four readers, four documents.

You don't need all four on the first day. Just don't put two of them on one page.

### Draw with text

A picture made in a drawing program can be hard to update, and nobody can see what changed. Tools such as Mermaid, PlantUML and Structurizr make the picture from a few lines of text. You can then review a diagram like any other change. Every diagram in this handbook is made this way. See the [primer](../primers/plantuml-and-mermaid.md).

## Let a machine do the checking

People forget steps. Machines don't mind doing the same thing two hundred times. **Continuous integration** runs the checks on every change.

```mermaid
flowchart LR
    S["Style and<br>quick tests"] --> I["Do the parts<br>work together?"]
    I --> H["Does a real<br>device work?"]
    H --> X["Security<br>scan"]
    X --> R["Signed<br>release"]
```
[[CAPTION:Figure]] Quick checks first, so that most mistakes are found in minutes.

Keep the first checks fast, because people stop waiting for slow ones. When a check fails, fix it at once. A light that is always red soon means nothing.

### Many small tests, a few large ones

| Test | What it answers | How many |
| :--- | :--- | :--- |
| **Unit** | Does this rule work? | Many. They take seconds |
| **Integration** | Do these parts agree with each other? | Some |
| **On the device** | Does it work on real hardware, with real power and radio? | A few, often at night |

[[CAPTION:Table]] Three sizes of test.

You need all three. The small tests would show that 1.8 degrees sets off a warning. Only the last would show that the radio stops working at that temperature. See the primers on [testing](../primers/testing-strategies.md) and [testing on hardware](../primers/hardware-in-the-loop-testing.md).

## In short

- Simple code, small changes, and a second pair of eyes.
- Agree what "ready" and "done" mean before you need to argue about it.
- Let machines do the checks that people forget.

## And finally

The greenhouse alarm was a small product, and it still needed all eight chapters. You won't get it all right first time. Take care over the hard decisions, make the easy ones quickly, and leave a note for whoever comes next.
