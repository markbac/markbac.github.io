---
title: API design and management
---

# API design and management

A plug and a socket are an agreement. The kettle doesn't know how the electricity is made, and the power station has never heard of your kettle. Either side can change, as long as the shape of the socket stays the same.

An **application programming interface** (API) is a socket for software. It says what you can ask for, how to ask, and what you will get back. Once people have plugged into it, changing its shape breaks their kettles. This chapter is about choosing the right kind, describing it clearly, and changing it without trouble.

## Kinds of API

| Kind | How it works | Good for | Described with |
| :--- | :--- | :--- | :--- |
| **REST** | Ask for things by address, over the web | Public services, and most ordinary needs | OpenAPI |
| **gRPC** | Call a function on another machine, with small, fast messages | Services inside your own system | `.proto` files |
| **GraphQL** | The caller lists exactly which fields it wants | Apps that combine many kinds of data on one screen | A GraphQL schema |
| **Messages** | Publish and subscribe through a broker | Devices and events | AsyncAPI |
| **WebSocket** | Keep a line open so that both sides can talk | Live screens and chat | Your own description |

[[CAPTION:Table]] Five kinds of API.

**If you aren't sure, choose REST.** Almost everyone can use it, and you can try it in a browser. Choose another when you can name the problem it solves.

A product can use several. In the greenhouse alarm, the sensor data arrives as messages, and the phone app uses REST.

```mermaid
flowchart LR
    G["Gateway<br>in the house"] -->|"Messages"| R["Readings service"]
    A["Phone app"] -->|"REST"| F["API gateway"]
    P["Partner's website"] -->|"REST"| F
    F --> R
    F --> D["Device service"]
```
[[CAPTION:Figure]] Different callers, different kinds of API.

## Data formats

The format is how a reading is written down for its journey. Text is easy for people to read. Binary formats are smaller, which matters when every byte costs battery.

| Format | Kind | Needs an agreed schema? | Choose it when |
| :--- | :--- | :--- | :--- |
| **JSON** | Text | No, but you should have one | People need to read it, and size doesn't matter much |
| **Protocol Buffers** | Binary | Yes | You want small messages and a strict agreement |
| **CBOR** | Binary | No | You want something like JSON, but small, on a tiny device |
| **MessagePack** | Binary | No | You want a smaller stand-in for JSON |

[[CAPTION:Table]] Four data formats.

Measure with your own data before you decide. How much you save depends on what you send.

A schema is an agreement that a machine can check. Here is a reading in Protocol Buffers. Notice that **the units are in the names**. That would have saved the three teams in [Chapter 2](02-architecture-vision-and-principles.md).

```protobuf
syntax = "proto3";

package greenhouse.v1;

message Reading {
  string device_id = 1;
  uint64 taken_at_utc_ms = 2;
  sint32 temperature_tenths_c = 3;  // 18 means 1.8 degrees Celsius
  uint32 battery_mv = 4;
}
```

The numbers after the equals signs identify each field. You can add new ones, but never reuse an old one. Small devices can use a library such as nanopb, which works without asking for extra memory while it runs. See the primers on [data formats](../primers/data-formats.md) and [CBOR](../primers/cbor.md), and the standard for [small binary messages](../standards/constrained-binary-payloads.md).

## One front door

When a system has many services, callers shouldn't need to know them all. An **API gateway** is the reception desk. It:

- checks who is calling
- limits how often they may call, and answers `429 Too Many Requests` when they overdo it
- sends each request to the right service
- stops sending requests to a service that is failing, so that it can recover
- adds a tracking number, so that you can follow one request through the whole system.

Keep the rules of your business out of it. A reception desk that also makes decisions becomes the place where everybody waits.

## Errors are part of the design

People see your errors more often than you would like. A good one says what went wrong and what to do next. RFC 9457 defines a standard shape:

```json
{
  "type": "https://api.example.com/problems/invalid-range",
  "title": "The dates are the wrong way round",
  "status": 400,
  "detail": "'from' is 12 March, which is after 'to', 3 March."
}
```

The standard for [API design and errors](../standards/api-design.md) has the full rules.

## Changing an API without breaking it

**Adding is safe. Removing and renaming are not.** You can add an optional field at any time. If you rename `temp` to `temperature`, every caller breaks.

When you must break something, publish a new version and run both for a while.

| Where the version goes | Example | Good and bad |
| :--- | :--- | :--- |
| **In the address** | `/v1/devices` | Easy to see, test and cache. **Best for most** |
| **In a header** | `API-Version: 1` | Keeps addresses clean, but it is harder to test and easy to forget |
| **In the query** | `/devices?v=1` | Easy to add, and easy to miss |

[[CAPTION:Table]] Three ways to mark a version.

### Retiring an old version

```mermaid
flowchart LR
    A["In use"] -->|"Tell people,<br>and give a date"| B["Deprecated<br>It still works"]
    B -->|"Help the last<br>callers to move"| C["Switched off"]
```
[[CAPTION:Figure]] No surprises: announce, help, then switch off.

Give people enough time. Six to twelve months is common, and devices that are hard to update may need years. Say it in the answers too, with two standard headers: `Deprecation` (RFC 9745) and `Sunset` (RFC 8594).

```http
Deprecation: @1798761600
Sunset: Thu, 30 Sep 2027 12:00:00 GMT
Link: <https://api.example.com/docs/move-to-v2>; rel="deprecation"
```

This version is out of favour from 1 January 2027, and is switched off on 30 September.

Then look at who is still calling. A header won't reach a program that nobody looks after. A phone call might.

## In short

- An API is an agreement, and other people build on it.
- Choose the plainest kind that does the job. Put units in the names.
- Add freely. Remove slowly, with a date and some help.

[Chapter 5](05-cloud-architecture.md) looks at where these services run.
