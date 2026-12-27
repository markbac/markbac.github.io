---
title: Diagrams as code
---

# Diagrams as code

You can draw a diagram with a mouse, or you can describe it in text and let a tool draw it. For a quick sketch, use whatever is nearest. For a diagram that has to stay true for years, text is better:

- **It lives with the code,** so the person who changes one can change the other.
- **You can review it.** A changed line in a pull request says exactly what's different.
- **Anybody can edit it.** Nobody has to find the original file or buy the right program.

You give up some control of the layout. A tool decides where the boxes go, and sometimes you won't like it. With small diagrams it rarely matters.

There are three tools worth knowing.

## Mermaid

[Mermaid](https://mermaid.js.org/) is the easiest one to start with. You type the diagram inside a Markdown page, and GitHub, GitLab and many others draw it for you.

````markdown
```mermaid
flowchart LR
    firmware["Firmware<br/>[C, FreeRTOS]"] -->|"Sends readings<br/>[MQTT over TLS]"| broker["Message broker"]
    broker -->|"Passes on readings<br/>[queue]"| worker["Reading service<br/>[Go]"]
```
````

```mermaid
flowchart LR
    firmware["Firmware<br/>[C, FreeRTOS]"] -->|"Sends readings<br/>[MQTT over TLS]"| broker["Message broker"]
    broker -->|"Passes on readings<br/>[queue]"| worker["Reading service<br/>[Go]"]
```

[[CAPTION:Figure]] A few lines of Mermaid, and what they draw.

An ordinary flowchart does the job, as long as you keep to the C4 rules yourself. Mermaid also has its own C4 diagrams, but its documentation still calls them experimental.

## PlantUML

[PlantUML](https://plantuml.com/) is older, and draws more kinds of diagram. It comes with a C4 library, so it knows what a person, a container and a component are.

```plantuml
@startuml
!include <C4/C4_Container>

Container(firmware, "Firmware", "C, FreeRTOS", "Measures the air and sends readings")
Container(broker, "Message broker", "MQTT", "Receives messages from every device")
Container(worker, "Reading service", "Go", "Checks and stores the readings")

Rel_R(firmware, broker, "Sends readings", "MQTT over TLS")
Rel_R(broker, worker, "Passes on readings", "queue")
@enduml
```

[[CAPTION:Figure]] The same diagram in PlantUML, with the C4 shapes.

This is the text behind it:

```text
@startuml
!include <C4/C4_Container>

Container(firmware, "Firmware", "C, FreeRTOS", "Measures the air and sends readings")
Container(broker, "Message broker", "MQTT", "Receives messages from every device")
Container(worker, "Reading service", "Go", "Checks and stores the readings")

Rel_R(firmware, broker, "Sends readings", "MQTT over TLS")
Rel_R(broker, worker, "Passes on readings", "queue")
@enduml
```

Start the file with the line for the level you're drawing:

| Level | First line |
| --- | --- |
| Context | `!include <C4/C4_Context>` |
| Containers | `!include <C4/C4_Container>` |
| Components | `!include <C4/C4_Component>` |
| Deployment | `!include <C4/C4_Deployment>` |

[[CAPTION:Table]] The C4 library is built in, so there's nothing to download.

These are the pieces that you'll use most:

| You write | You get |
| --- | --- |
| `Person(id, "Name", "What they do")` | A person |
| `System(id, "Name", "What it does")` | One of your systems |
| `System_Ext(id, "Name", "What it does")` | Somebody else's system |
| `Container(id, "Name", "Made with", "What it does")` | A container |
| `ContainerDb(id, "Name", "Made with", "What it holds")` | A container that stores data |
| `Component(id, "Name", "Made with", "What it does")` | A component |
| `Rel(from, to, "What happens", "How")` | An arrow |
| `System_Boundary(id, "Name") { ... }` | A box round the containers of one system |
| `Container_Boundary(id, "Name") { ... }` | A box round the components of one container |
| `Deployment_Node(id, "Name", "Kind") { ... }` | Something that other things run on |

[[CAPTION:Table]] The most useful parts of the C4 library.

PlantUML needs Java, and sometimes Graphviz.

## Structurizr

With Mermaid and PlantUML, you describe each diagram. With [Structurizr](https://structurizr.com/), you describe the **system**, once, and then say which diagrams you'd like.

```mermaid
flowchart LR
    M["One description<br/>of the system"] --> A["Context"]
    M --> B["Containers"]
    M --> C["Components"]
    M --> D["Deployment"]
```

[[CAPTION:Figure]] Change a name in one place, and it changes in every diagram.

That's the point of it. The diagrams can't disagree. It takes longer to set up, so it's worth it when you have several diagrams of one system. The [Structurizr chapter](06-structurizr-dsl-reference.md) has a complete example.

## Which one?

| If you want | Use |
| --- | --- |
| One small diagram on a page | Mermaid |
| A C4 diagram that looks like one | PlantUML |
| A sequence, state or timing diagram | Either. PlantUML has more kinds |
| Several diagrams of one system that must agree | Structurizr |

[[CAPTION:Table]] Choosing a tool.

Start with the simplest one that works. It's easy to move later, because the hard part is deciding what goes in the diagram.

## How this site does it

The diagrams here are drawn by [techwright](https://github.com/markbac/techwright). It finds the text in each page and turns it into a picture for the website, the PDF and the Word file. To draw one file while you're working on it:

```bash
techwright diagram context.puml -o context.svg
```

Techwright runs PlantUML and the others in a container, so you don't have to install them.
