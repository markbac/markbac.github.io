---
title: Languages and frameworks
---

# Languages and frameworks

Programming languages, the formats that carry data between them, and the rules for writing them well. The [Tech Radar](index.md) page says what the rings mean.

## Adopt

| Entry | What it's for | Topics |
| --- | --- | --- |
| [C](../standards/c-coding-standard.md) | Small devices, drivers and anything close to the hardware. It does exactly what you say, including your mistakes, so use a coding standard and a checker. | embedded |
| C++ | Larger embedded systems and gateways, where C gets repetitive. Agree on which parts of the language you'll use, because there's a lot of it. | embedded |
| C# | Business systems, desktop tools and test benches. A calm, productive language with good tools around it. | cloud |
| Go | Network services and command-line tools. It's small enough to learn in a week, and it builds into one file that you can copy anywhere. | cloud |
| [GraphQL](../handbook/04-api-design-and-management.md) | Screens that need data from several places at once. The caller asks for exactly what it wants. For a simple service, REST is less work. | architecture, data |
| [JSON](../primers/data-formats.md) | Data between programs, when people may need to read it too. If every byte costs battery or money, use something smaller. | data |
| [Markdown](../primers/docs-as-code.md) | Documents that live next to the code. It's plain text, so you can review a change to it like any other. | docs |
| [Protocol Buffers](../standards/constrained-binary-payloads.md) | Small, strict messages between services or from devices. Both ends share one definition. You can't read the bytes by eye, so plan how you'll debug. | data, embedded |
| [Python](../standards/python.md) | Scripts, tests, data work and tools. It's quick to write and easy to read, but it's the wrong choice for tight timing. | delivery |
| [Rust](../primers/rust-for-systems.md) | Code that must be fast and must not corrupt memory. The compiler catches mistakes that C lets through. Allow time to learn it. | embedded, security |
| [YAML](../primers/data-formats.md) | Settings that people write by hand. Watch the spaces, and put quotes round anything that could be read as a number or as yes or no. | data, delivery |

[[CAPTION:Table]] Languages and formats that I'd use.

## Assess

| Entry | What it's for | Topics |
| --- | --- | --- |
| [CERT C](../guides/deep-dives/misra-c.md) | Rules for writing C that is harder to attack. It adds a security view to the safety view of MISRA C. | security, embedded |
| [MISRA C++](../guides/deep-dives/misra-c.md) | Rules for C++ where a failure could hurt somebody. The 2023 edition covers modern C++. | embedded |

[[CAPTION:Table]] Languages and formats to look into.
