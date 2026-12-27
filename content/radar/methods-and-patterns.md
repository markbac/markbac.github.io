---
title: Methods and patterns
---

# Methods and patterns

Ways to design a system, write it down, check it and deliver it. The [Tech Radar](index.md) page says what the rings mean.

## Adopt

| Entry | What it's for | Topics |
| --- | --- | --- |
| [Architecture decision records](../guides/decision-records.md) | Writing down what you decided and why, on a page or less. It saves the next person from having the same argument. | architecture, docs |
| [Agile](../primers/agile-development.md) | Working in short steps and learning from each one. If nothing changes after you've learned something, it's only meetings. | delivery |
| [arc42](../handbook/01-introduction-to-architecture.md) | A ready-made outline for describing an architecture. Leave out the sections that you don't need. | architecture, docs |
| [AsyncAPI](../primers/openapi-and-asyncapi.md) | Describing the messages that a system sends and receives, as OpenAPI does for web requests. | architecture, data |
| Barr Group Embedded C Coding Standard | Rules for embedded C that aim to prevent bugs, not just to tidy the layout. A shorter read than MISRA C. | embedded |
| [C4 model](../guides/c4-model/index.md) | Drawing a system at four levels of zoom, so that each reader gets the picture they need. The first two are enough for most. | architecture, docs |
| [CI/CD](../primers/cicd-pipelines.md) | Building, testing and releasing every change in the same way. Small, frequent releases are easier to fix. | delivery |
| [Definition of done](../templates/definition-of-done.md) | Agreeing what "finished" means before you start. | delivery |
| [Diátaxis](../guides/deep-dives/docs-diagrams-and-architecture-as-code.md) | Sorting documents into four kinds: lessons, how-to guides, reference and explanation. Most confusing pages are two kinds at once. | docs |
| [Docs as code](../primers/docs-as-code.md) | Keeping documents with the code, and reviewing them in the same way. They stay true for longer. | docs, delivery |
| [Domain-driven design](../primers/domain-driven-design.md) | Building the software around the words that the business uses. Worth it when the business rules are the hard part. | architecture |
| [DRY](../primers/design-principles.md) | Don't repeat yourself: keep each fact in one place. Two things that look alike today may still need to change separately. | architecture |
| [Edge computing for IoT](../primers/edge-computing-for-iot.md) | Doing work near the device and not in the cloud. It's quicker, it uses less data, and it carries on when the connection drops. | iot, architecture |
| [ETSI EN 303 645](../primers/etsi-en-303-645.md) | The basic security rules for connected things in the home. Start here: no shared passwords, a way to report faults, and safe updates. | security, iot |
| [Event storming](../primers/event-storming.md) | A workshop where people put what happens in the business on a wall, in order. You find the gaps very quickly. | architecture |
| [Event streaming](../primers/kafka-event-streaming.md) | Keeping a running record of events that many systems can read, and read again. It's a lot to run for a small job. | cloud, data |
| [Event-driven architecture](../primers/event-driven-architecture.md) | Parts that announce what happened and don't call each other. They're easier to change, but it's harder to follow one request from end to end. | architecture |
| [gRPC](../handbook/04-api-design-and-management.md) | Fast calls between your own services, with a strict definition of each one. For outside users, REST is easier to try. | architecture, cloud |
| [Hexagonal architecture](../primers/hexagonal-architecture.md) | Keeping the important rules away from databases, screens and networks. You can then test them without any of those. | architecture |
| [Kanban](../primers/scrum-vs-kanban.md) | Showing the work, and limiting how much is in progress. It suits work that arrives when it likes. | delivery |
| [KISS](../primers/design-principles.md) | Keep it simple. The simplest design that does the job is easier to understand, test and fix. | architecture |
| [Layered architecture](../handbook/03-architecture-patterns.md) | Splitting a system into levels, such as screen, rules and data. Everybody understands it, which is a good reason to choose it. | architecture |
| [Lightweight architecture evaluation](../primers/lightweight-architecture-evaluations.md) | Checking a design in an afternoon by asking what could go wrong. Do it while changing your mind is still cheap. | architecture |
| [Microservices](../primers/modular-monolith-vs-microservices.md) | Separate services that separate teams can release when they like. You pay for it in networks, monitoring and testing, so have a reason. | architecture, cloud |
| [MISRA C](../standards/misra-c.md) | Rules for C where a failure could hurt somebody. Each rule comes with its reason, so you can learn from it even if you don't have to follow it. | embedded |
| [Modular monolith](../primers/modular-monolith-vs-microservices.md) | One program with clear walls inside it. A good place to start, because you can split it later if you need to. | architecture |
| [OAuth 2.0](../primers/oauth-and-oidc.md) | Letting one program act for you in another, without giving it your password. Use a well-known library and don't write your own. | security |
| [OWASP](../primers/owasp-top-10.md) | Free, practical advice on web security. The Top 10 is a good first read. | security |
| [PEP 8](../standards/python.md) | The usual style for Python. Let a tool apply it, and stop talking about it. | delivery |
| [REST](../primers/rest-apis.md) | Web services that anybody can call and understand. The normal choice unless you have a reason to do something else. | architecture, cloud |
| [Scrum](../primers/scrum-vs-kanban.md) | Working in fixed blocks of up to a month, with a goal for each. It helps a new team to find a rhythm. | delivery |
| [TOGAF](../handbook/01-introduction-to-architecture.md) | A way of managing architecture across a whole organisation. It's large. Take the parts that solve a problem you have. | architecture |
| [UML](../primers/plantuml-and-mermaid.md) | An agreed set of diagram shapes. Sequence and state diagrams are the ones most worth knowing. | architecture, docs |
| [YAGNI](../primers/design-principles.md) | You aren't going to need it. Build it when you do, because by then you'll know what it should be. | architecture |

[[CAPTION:Table]] Methods and patterns that I'd use.

## Assess

| Entry | What it's for | Topics |
| --- | --- | --- |
| [CQRS](../handbook/03-architecture-patterns.md) | Separate models for reading data and for changing it. Useful when the two are very different, and extra work when they aren't. | architecture, data |
| [Definition of ready](../templates/definition-of-ready.md) | Agreeing what you need to know before you start something. Keep it short, or it becomes a reason not to start. | delivery |
| [Event sourcing](../primers/event-driven-architecture.md) | Storing every change, and working out the present from the past. You get a full history, and old events that you must be able to read for ever. | architecture, data |
| [ISO/IEC 30141](../primers/iso-30141.md) | A standard set of words and pictures for describing an IoT system. Helpful when several organisations must agree. | iot, architecture |
| [RFC 9457](../standards/api-design.md) | One standard shape for the errors that a web service returns. It's a small change, and callers will thank you. | architecture, data |
| rRPC | Remote calls that can send results back as they arrive, not all at the end. Look first at what gRPC streaming already gives you. | architecture |
| [SEI ATAM](../primers/lightweight-architecture-evaluations.md) | A thorough way to test a design against what matters most, and to see what you give up. It takes days, so save it for the big decisions. | architecture |
| SEI CBAM | Adds money to ATAM: what each design choice would cost, and what it would be worth. | architecture |
| Service-oriented architecture | Large, shared services for a whole organisation. You'll meet it in older systems, and it helps to know why it was built that way. | architecture |
| [V-model](../primers/sdlc-models.md) | Pairing each design step with a test step. Common where safety must be proved. | delivery, embedded |
| [Zachman Framework](../handbook/01-introduction-to-architecture.md) | A grid of questions about an organisation: what, how, where, who, when and why. Good for finding what nobody has thought about. | architecture |

[[CAPTION:Table]] Methods and patterns to look into.

## Hold

| Entry | What it's for | Topics |
| --- | --- | --- |
| [Waterfall](../primers/sdlc-models.md) | Finishing each stage before the next one starts. You find out whether you were right at the end, when it costs the most to change. | delivery |

[[CAPTION:Table]] Methods and patterns to move away from.
