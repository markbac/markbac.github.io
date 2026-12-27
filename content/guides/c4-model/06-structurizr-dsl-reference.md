---
title: Structurizr
---

# Structurizr

With Structurizr, you describe a system once and get all of its C4 diagrams from that. This page shows how, with the air sensor from the other chapters.

The whole description is in one file: [`workspace.dsl`](https://github.com/markbac/markbac.github.io/raw/main/content/guides/c4-model/files/workspace.dsl). It's about 120 lines long and gives five diagrams. Copy it, and change it into your own.

## The three parts

A workspace has a **model**, some **views** and some **styles**.

```mermaid
flowchart LR
    A["Model<br/>What exists, and<br/>who talks to whom"] --> B["Views<br/>Which part of it<br/>to show"]
    B --> C["Styles<br/>What it<br/>looks like"]
```

[[CAPTION:Figure]] Most of the work is in the model.

### The model: what exists

You write people, systems, containers and components inside each other, in the same way as they are in real life:

```text
resident = person "Resident" "Wants to know if the air at home is healthy."

sensor = softwareSystem "Air sensor" "Measures temperature, humidity and air quality." {
    flash = container "Flash memory" "Settings and keys." "LittleFS" "Database"
    firmware = container "Firmware" "Measures the air." "C, FreeRTOS on ESP32-S3" {
        sampler = component "Sampler" "Takes readings and averages them." "task"
        mqtt = component "MQTT client" "Sends readings." "task"
    }
}
```

The order of the text matters: the name, what it does, what it's made with, and then any tags. It's easy to leave one out and have the technology appear as the description. If a diagram looks odd, check that first.

### The model: who talks to whom

```text
sampler -> mqtt "Hands over readings" "queue"
mqtt -> broker "Sends readings" "MQTT over TLS"
```

Each line says from, to, what happens, and how. Describe the arrows between the **smallest** boxes. Structurizr works out the rest: if the MQTT client talks to the broker, then the sensor talks to the cloud service.

### The model: where it runs

```text
live = deploymentEnvironment "Live" {
    deploymentNode "Home" {
        deploymentNode "Sensor board" "ESP32-S3" {
            containerInstance firmware
            containerInstance flash
        }
    }
}
```

You don't describe the firmware again. You say where a copy of it lives.

### The views

```text
views {
    systemContext sensor "Context" "The sensor and what's around it." {
        include *
        autoLayout lr
    }
    component firmware "Firmware" "The main pieces of the firmware." {
        include *
        autoLayout lr
    }
}
```

`include *` means everything that belongs in this kind of view. `autoLayout lr` arranges it from left to right, and `tb` arranges it from top to bottom. If a view is too full, write `exclude` and a name, or make two views.

### The styles

```text
styles {
    element "Database" {
        shape Cylinder
    }
    element "External" {
        background #999999
        color #ffffff
    }
}
```

A style applies to everything with that tag. "Person" and "Container" are tags that Structurizr adds for you. "Database" and "External" are ours.

## Working with it

These commands use [techwright](https://github.com/markbac/techwright). Structurizr has its own tools too, which do the same jobs.

| To | Run |
| --- | --- |
| Check the file for mistakes | `techwright c4 check workspace.dsl --strict` |
| Look round it in a browser | `techwright c4 up workspace.dsl` |
| Make pictures, or Mermaid and PlantUML text | `techwright c4 export -f svg mermaid -o build/c4` |
| See what has changed in the model | `techwright c4 diff --from main workspace.dsl` |

[[CAPTION:Table]] The commands you'll use most.

Run the check whenever somebody changes the file, as you would run a test. In a GitHub workflow it's one step:

```yaml
- name: Check the architecture model
  run: techwright c4 check docs/workspace.dsl --strict
```

## Advice for devices

- **Use tags for things you'll want to pick out.** For example, tag whatever stays powered while the device sleeps.
- **Put the bus on the arrow,** such as "I2C" or "SPI". Leave speeds and voltages for the hardware documents, unless a reader needs them.
- **Stop at components.** If you describe every function, you'll have to change the model every day.
- **Keep one file per product.** If it gets too long, `!include` can bring in other files.

## When it isn't worth it

If you have one or two diagrams, Mermaid or PlantUML is less work. Structurizr starts to pay off at about four or five diagrams of the same system, or when several teams change them.

Next: [deployment and behaviour](07-deployment-and-dynamics.md).
