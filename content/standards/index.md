---
title: Standards
book_title: Standards
author: Mark Bacon
---

# Standards

Rules and advice for writing code, designing interfaces and building connected devices. They're general, so take what helps and change what doesn't fit your team.

The [Guidelines](../guidelines/index.md) say how the engineering is run, and require a coding standard for each language ([EG-013](../guidelines/coding-standard.md)). These pages are those standards, and the device and interface standards that sit alongside them. The [Guides](../guides/index.md) go into depth, and the [Primers](../primers/index.md) introduce the topics.

**Start here:** use the standard for the language or interface that you're working on. You don't need to read them all. If you design systems, begin with [Software architecture principles](software-architecture-principles.md).

## Coding

[[CAPTION:Table]] Coding standards.

| Standard | Covers |
| --- | --- |
| [C coding standard](c-coding-standard.md) | The rules that prevent bugs, and layout, names, functions and comments. Mostly for firmware |
| [MISRA C](misra-c.md) | What MISRA C is for, what to do with a warning, and when it's fine to break a rule |
| [Python for supporting tools](python.md) | Writing scripts that somebody else can read, with one to copy |

## Design and interfaces

[[CAPTION:Table]] Design and interfaces standards.

| Standard | Covers |
| --- | --- |
| [Software architecture principles](software-architecture-principles.md) | 23 well-known ideas, each with a reason and a warning |
| [API design and error handling](api-design.md) | Addresses, methods, status codes, errors, lists, versions and trying again |
| [Unique identifiers](unique-identifiers.md) | Choosing between counters, UUIDs and the others, and why order matters |
| [Designing LwM2M objects and resources](lwm2m-objects.md) | What goes in an object, and who may read, write or start things |

## Connected devices

[[CAPTION:Table]] Connected devices standards.

| Standard | Covers |
| --- | --- |
| [IoT device architecture principles](iot-device-architecture-principles.md) | 47 principles for a whole device, each with a way to check it |
| [Battery budgeting and power profiling](iot-battery-budgeting.md) | Working out how long a battery lasts, and then measuring it |
| [Constrained binary payloads](constrained-binary-payloads.md) | Sending the same facts in fewer bytes, with CBOR or Protocol Buffers |
| [Offline storage and synchronisation](iot-edge-offline-storage.md) | Keeping data safe while a device is offline, and catching up afterwards |
| [Serialisation, provisioning and factory test](device-serialisation-and-factory-test.md) | Giving each device an identity and a key, testing it and locking it |
